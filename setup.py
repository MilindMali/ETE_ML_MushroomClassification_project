import setuptools

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()


__version__ = "1.0.0"

REPO_NAME = "Mushrooms-Classification-project-with-MLflow"
AUTHOR_USER_NAME = "MilindMali941"
USER_NAME = "Milind Mali"
AUTHOR_EMAIL = "milindmali108@gmail.com"


setuptools.setup(
    name=USER_NAME,
    version=__version__,
    author=AUTHOR_USER_NAME,
    author_email=AUTHOR_EMAIL,
    description="A small python package for ml app",
    long_description=long_description,
    long_description_content="text/markdown",
    package_dir={"": "src"},
    packages=setuptools.find_packages(where="src")
)