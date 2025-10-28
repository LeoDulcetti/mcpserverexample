from mcpserver.deployment import mcp

def main():
    mcp.run()

if __name__ == "__main__":
    main()

# We need to add some more things to the pyproject.toml file to make it work.
# How to build and deploy it we need to add this: 
#[project.scripts]
#mcp-server = "mcpserver.__main__:main"

#[build-system]
#requires = ["setuptools"]
#build-backend = "setuptools.build_meta"

#[tool.setuptools]
#package-dir = {"" = "src"}

#[tool.setuptools.packages.find]
#where = ["src"]

# Now we are going to package it up and upload it to a package manager (GitHub) so that everyoe can download it and access it.
# If we run uv run mcp-server we should be able to run the server from anywhere on our computer.