from setuptools import setup, find_packages

setup(
    name="metabase-mcp",
    version="0.1.0",
    packages=find_packages(),
    package_data={
        '': ['**/*.py', '**/*.txt', '**/*.md'],
    },
    include_package_data=True,
    install_requires=[
        "mcp>=1.2.0",
        "httpx>=0.24.0",
        "flask[async]>=3.1.0",
        "python-dotenv>=0.19.0",
        "cryptography>=41.0.0",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "metabase-mcp=iflow_mcp_sazboxai_metabase_mcp.src.server.mcp_server:run_mcp_server",
        ],
    },
)