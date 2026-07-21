import json
import re

from git_utils import get_project_files
from parser_utils import extract_methods
from llm_utils import get_llm, ask_llm, split_text


IMPORTANT_KEYWORDS = [
    "Controller",
    "ServiceImpl",
    "RepositoryImpl",
    "Config"
]

IMPORTANT_FILES = {
    "pom.xml",
    "README.md",
    "application.yml",
    "application.yaml",
    "application.properties",
    "schema.sql",
    "data.sql"
}


def should_use_llm(path):
    file_name = path.name

    if file_name in IMPORTANT_FILES:
        return True

    return any(
        keyword in file_name
        for keyword in IMPORTANT_KEYWORDS
    )


def extract_classes(code):
    return re.findall(
        r"\b(?:class|interface|enum)\s+(\w+)",
        code
    )


def generate_local_description(
        path,
        classes,
        methods):

    if path.suffix != ".java":
        return (
            f"{path.name} configuration/resource file."
        )

    if classes:
        return (
            f"Defines "
            f"{', '.join(classes)} "
            f"and contains "
            f"{len(methods)} methods."
        )

    return (
        f"Contains "
        f"{len(methods)} methods."
    )


def describe_file(
        llm,
        path,
        code,
        methods):

    summaries = []

    signatures = [
        m.get("signature", "")
        for m in methods
    ]

    for chunk in split_text(code):

        prompt = (
            "Analyze this project file.\n"
            "Return valid JSON.\n"
            '{"summary":"..."}\n\n'
            f"File: {path}\n"
            f"Methods: {signatures}\n\n"
            f"{chunk}"
        )

        try:
            result = ask_llm(
                llm,
                prompt
            )

            summary = result.get(
                "summary",
                ""
            )

            if (
                summary
                and summary not in summaries
            ):
                summaries.append(summary)

        except Exception as e:
            print(
                f"Failed {path}: {e}"
            )

    return " ".join(summaries)


def analyze(
        repo_path,
        repo_label,
        output,
        use_llm,
        model):

    llm = (
        get_llm(model)
        if use_llm
        else None
    )

    files = []
    total_methods = 0
    llm_files = 0

    for path in get_project_files(
            repo_path):

        relative = str(
            path.relative_to(repo_path)
        )

        code = path.read_text(
            encoding="utf-8",
            errors="ignore"
        )

        if path.suffix == ".java":

            methods = extract_methods(
                code
            )

            classes = extract_classes(
                code
            )

        else:
            methods = []
            classes = []

        total_methods += len(
            methods
        )

        if (
            llm
            and should_use_llm(path)
        ):

            print(
                f"LLM -> {relative}"
            )

            description = (
                describe_file(
                    llm,
                    relative,
                    code,
                    methods
                )
            )

            llm_files += 1

        else:

            description = (
                generate_local_description(
                    path,
                    classes,
                    methods
                )
            )

        files.append({
            "path": relative,
            "classes": classes,
            "description":
                description,
            "methods": methods
        })

    report = {

        "repository":
            repo_label,

        "project_overview": {
            "purpose":
                "Spring Boot REST API for Sakila database.",

            "architecture":
                "Layered architecture using controllers, services, repositories, DTOs and entities.",

            "technologies": [
                "Spring Boot",
                "Spring Security",
                "JPA",
                "Redis",
                "JWT",
                "QueryDSL"
            ]
        },

        "token_handling": {
            "strategy":
                "RecursiveCharacterTextSplitter",

            "optimization":
                "All files are scanned locally while only important architectural files are summarized using LLM."
        },

        "statistics": {
            "files":
                len(files),

            "methods":
                total_methods,

            "llm_analyzed_files":
                llm_files,

            "local_files":
                len(files)
                - llm_files
        },

        "files":
            files
    }

    output.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    output.write_text(
        json.dumps(
            report,
            indent=2
        ),
        encoding="utf-8"
    )

    print(
        f"Saved: {output}"
    )