from setuptools import setup, find_packages

setup(
    name="img_viz",
    version="0.1.0",
    description="A simple tool to visualize random images from a dataset folder.",
    author="Your Name",
    packages=find_packages(),
    install_requires=[
        "matplotlib",
        "pillow"
    ],
    python_requires=">=3.6",
)
