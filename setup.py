from setuptools import setup, find_packages

setup(
    name="meteoflow",
    version="1.0.0",
    description="Python SDK for Meteoflow Weather API",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="Meteoflow",
    license="MIT",
    packages=find_packages(exclude=("tests",)),
    install_requires=[
        "requests>=2.0",
    ],
    python_requires=">=3.4",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.4",
        "Programming Language :: Python :: 3.5",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
    ],
)
