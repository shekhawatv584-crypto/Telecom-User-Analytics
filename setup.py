
from setuptools import setup, find_packages

setup(
    name="telecom-analytics",
    version="1.0.0",
    description="Telecom Data Cleaning and Feature Engineering Package",
    packages=find_packages(),
    install_requires=[
        "pandas>=1.5,<3.0",
        "numpy>=1.23,<2.5"
    ],
    python_requires=">=3.8"
)
