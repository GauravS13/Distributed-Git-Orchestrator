from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="distributed-git-orchestrator",
    version="2.0.0",
    author="DGO Team",
    author_email="team@distributed-git-orchestrator.dev",
    description="Intelligent Multi-Repository Orchestration Tool with AI, Security, Analytics & Cloud Integration",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-org/distributed-git-orchestrator",
    py_modules=[
        "distributed_git_orchestrator",
        "enhanced_distributed_git_orchestrator",
        "enhanced_distributed_git_orchestrator_simple"
    ],
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Version Control :: Git",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "enhanced": [
            "transformers>=4.30.0",
            "sentence-transformers>=2.2.0",
            "openai>=0.27.0",
            "bandit>=1.7.0",
            "safety>=2.3.0",
            "cryptography>=41.0.0",
            "prometheus-client>=0.17.0",
            "matplotlib>=3.7.0",
            "seaborn>=0.12.0",
            "psutil>=5.9.0",
            "docker>=6.1.0",
            "kubernetes>=27.0.0",
            "boto3>=1.28.0",
            "azure-identity>=1.14.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "dgo=distributed_git_orchestrator:cli",
            "dgo-enhanced=enhanced_distributed_git_orchestrator:cli",
            "dgo-simple=enhanced_distributed_git_orchestrator_simple:cli",
        ],
    },
    keywords="git, orchestration, multi-repository, microservices, ai, security, analytics, cloud",
    project_urls={
        "Bug Reports": "https://github.com/your-org/distributed-git-orchestrator/issues",
        "Source": "https://github.com/your-org/distributed-git-orchestrator",
        "Documentation": "https://github.com/your-org/distributed-git-orchestrator#readme",
    },
)
