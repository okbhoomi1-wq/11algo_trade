from setuptools import setup, find_packages

setup(
    name="ShoonyaAlgoTrader",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        "pyotp",
        "requests",
        "pandas",
        "numpy",
        "matplotlib",
        "pytz",
        "pyyaml",
        "git+https://github.com/Shoonya-Dev/ShoonyaApi-py.git"
    ],
)
