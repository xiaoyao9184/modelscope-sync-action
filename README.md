# modelscope-sync-action

A GitHub action that'll sync files from a GitHub repo with ModelScope.

A example workflow using this can be found in this project [ms-studio-sync](.github/workflows/ms-studio-sync.yml).

## Usage

The first step is to add a ModelScope access token with write access to your repo
as a GitHub Secret. Below, mine is called `MODELSCOPE_TOKEN`. Then, you can use
this action in your repo as shown below.

```yaml
uses: xiaoyao9184/modelscope-sync-action@main
with:
  # The local path of the repo you are syncing from. Defaults to '.'
  repo_path: '.'

  # The GitHub repo you are syncing from. Optional.
  #
  # If provided, it will ignore `repo_path` and checkout this GitHub repo.
  github_repo_id: ''

  # The ModelScope repo id you want to sync to. (ex. 'namespace/reponame')
  # A repo with this name will be created if it doesn't exist. Required.
  modelscope_repo_id: ''

  # ModelScope token with write access. Required.
  # Here, we provide a token that we called `MODELSCOPE_TOKEN` when we added the
  # secret to our GitHub repo.
  modelscope_token: ${{ secrets.MODELSCOPE_TOKEN }}

  # The type of repo you are syncing to: model, dataset, or studio.
  # Defaults to studio.
  repo_type: 'studio'

  # If true and the ModelScope repo doesn't already exist, it will be created
  # as a private repo.
  #
  # Note: this param has no effect if the repo already exists.
  private: false

  # If repo type is studio, specify the Studio SDK.
  #
  # This option is especially important if the repo has not been created yet.
  # It won't really be used if the repo already exists.
  sdk_type: 'gradio'

  # If provided, subdirectory will determine which directory of the repo will be synced.
  # By default, this action syncs the entire GitHub repo.
  subdirectory: ''

  # If true, the action will include the README.md file in the sync.
  # Defaults to false.
  include_readme: false

  # If true, the action will generate a commit message with original git commit info for the sync.
  # Defaults to false.
  generate_message: false
```
