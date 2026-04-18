from setuptools import setup, find_packages

setup(
    name="broadcast-server",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "websockets",
        "colorama",
        "python-dotenv",
        "aioconsole"
    ],
    entry_points={
        "console_scripts": [
            "broadcast-server=cli.main:main",
        ]
    }
)
