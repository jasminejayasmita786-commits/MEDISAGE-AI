from setuptools import setup, find_packages

with open("requirements.txt") as f:
    reqq = f.read().splitlines()

setup(
    name="llm_project",
    packages=find_packages(),
    install_requires=reqq,
)