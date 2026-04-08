from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="avito-sdk",
    version="0.1.0",
    author="sergeyyvalkov-dev",
    author_email="sergeyyvalkov@gmail.com",
    description="Python SDK для работы с API Avito",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/sergeyyvalkov-dev/avito-sdk",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.28.0",
    ],
    project_urls={
        "Bug Reports": "https://github.com/sergeyyvalkov-dev/avito-sdk/issues",
        "Source": "https://github.com/sergeyyvalkov-dev/avito-sdk",
    },
)
