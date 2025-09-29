from importlib import resources

with (
    resources.files('static')
    .joinpath('aws_terraform_best_practices.md')
    .open('r', encoding='utf-8') as f
):
    AWS_TERRAFORM_BEST_PRACTICES = f.read()


with (
    resources.files('static')
    .joinpath('terraform_workflow_guide.md')
    .open('r', encoding='utf-8') as f
):
    TERRAFORM_WORKFLOW_GUIDE = f.read()