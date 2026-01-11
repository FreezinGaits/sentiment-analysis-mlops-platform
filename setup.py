from setuptools import find_packages, setup

setup(
    name='src',
    packages=find_packages(),
    version='0.1.0',
    description='An end-to-end MLOps platform for sentiment analysis covering experiment tracking, feature engineering, model training, hyperparameter tuning, CI/CD, containerization, and cloud deployment using MLflow, DVC, Docker, GitHub Actions, and AWS.',
    author='Gautam Sharma',
    license='MIT',
)
