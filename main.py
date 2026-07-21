from dotenv import load_dotenv
import argparse
from pathlib import Path
from git_utils import clone_repo
from analyzer import analyze

load_dotenv()

parser = argparse.ArgumentParser()
parser.add_argument("--repo")
parser.add_argument("--path")
parser.add_argument("--output", default="output/codebase_analysis.json")
parser.add_argument("--model", default="gpt-4.1-mini")
parser.add_argument("--no-llm", action="store_true")
args = parser.parse_args()

if args.path:
    repo_path = Path(args.path)
    repo_label = args.path
else:
    repo_path = clone_repo(args.repo)
    repo_label = args.repo

analyze(repo_path, repo_label, Path(args.output),
         not args.no_llm, args.model)
