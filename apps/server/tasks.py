from invoke import run, task


@task
def test(context):
    run("coverage run --source='jumbo/' manage.py test")


@task
def lint(context):
    run("pylint jumbo/")
