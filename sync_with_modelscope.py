from git import Repo
import textwrap
import os

from modelscope.hub.api import HubApi


MODELSCOPE_ENDPOINT = "https://modelscope.ai"


def _get_username(user):
    for attr in ("username", "name"):
        value = getattr(user, attr, None)
        if value:
            return value
    if isinstance(user, dict):
        return (
            user.get("username")
            or user.get("name")
            or user.get("data", {}).get("username")
            or user.get("data", {}).get("name")
        )
    return None


def _repo_url(endpoint: str, repo_id: str, repo_type: str):
    if repo_type == "model":
        return f"{endpoint}/models/{repo_id}"
    if repo_type == "dataset":
        return f"{endpoint}/datasets/{repo_id}"
    if repo_type == "studio":
        return f"{endpoint}/studios/{repo_id}"
    return f"{endpoint}/{repo_type}/{repo_id}"


def _as_bool(value):
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return value.lower() in ("1", "true", "yes", "on")
    return bool(value)


def main(
    repo_id: str,
    directory: str,
    repo_type: str = "studio",
    sdk_type: str = "gradio",
    private: bool = False,
    include_readme: bool = False,
    generate_message: bool = False,
    endpoint: str = None,
    token: str = None,
):
    print("Syncing with ModelScope...")

    private = _as_bool(private)
    include_readme = _as_bool(include_readme)
    generate_message = _as_bool(generate_message)
    endpoint = endpoint or os.getenv("MODELSCOPE_ENDPOINT", MODELSCOPE_ENDPOINT)
    token = token or os.getenv("MODELSCOPE_API_TOKEN") or os.getenv("MODELSCOPE_API_KEY") or None
    api = HubApi(token=token, endpoint=endpoint)

    if "/" not in repo_id:
        # Case namespace is implicit
        username = _get_username(api.whoami())
        if not username:
            raise ValueError(
                "Failed to infer ModelScope username from token. "
                "Please pass repo_id as 'namespace/name'."
            )
        repo_id = f"{username}/{repo_id}"
    print(f"\t- Repo ID: {repo_id}")

    print(f"\t- Directory: {directory}")

    exists = api.repo_exists(repo_id=repo_id, repo_type=repo_type)
    if not exists:
        visibility = "private" if private else "public"
        if repo_type == "studio":
            api.create_repo(
                repo_id=repo_id,
                repo_type=repo_type,
                exist_ok=True,
                visibility=visibility,
                sdk_type=sdk_type,
            )
        else:
            api.create_repo(
                repo_id=repo_id,
                repo_type=repo_type,
                exist_ok=True,
                visibility=visibility,
            )
        url = _repo_url(endpoint, repo_id, repo_type)
        print(f"\t- Repo URL: {url}")

    # Sync folder
    ignore_patterns = ["*.git*", "*README.md*"]
    if include_readme:
        ignore_patterns.remove("*README.md*")
    commit_message = generate_commit_message(generate_message, directory)
    commit_url = api.upload_folder(
        folder_path=directory,
        repo_id=repo_id,
        repo_type=repo_type,
        commit_message=commit_message,
        ignore_patterns=ignore_patterns
    )
    print(f"\t- Repo synced: {commit_url}")


def generate_commit_message(generate_message: bool, directory: str):
    commit_message = "Synced repo using 'modelscope-sync-action' Github Action"
    if generate_message:
        try:
            repo = Repo(directory, search_parent_directories=True)
            remote_url = repo.remotes.origin.url
            commit_id = repo.head.commit.hexsha
            action_repository = os.getenv("GITHUB_ACTION_REPOSITORY", "Unknown")
            action_ref = os.getenv("GITHUB_ACTION_REF", "Unknown")
            return textwrap.dedent(f"""\
                {commit_message}

                original:
                    - remote: "{remote_url}"
                    - commit: "{commit_id}"
                modelscope-sync-action:
                    - repository: "{action_repository}"
                    - ref: "{action_ref}"
            """)
        except Exception as e:
            print(f"Failed to generate commit message: {e}")
    return commit_message

if __name__ == "__main__":
    from fire import Fire

    Fire(main)
