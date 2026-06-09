# Python Project Template

This project is a template for creating Python projects that follows the Python Standards declared in PEP 621. It uses a pyproject.yaml file to configure the project and Flit to simplify the build process and publish to PyPI. Flit simplifies the build and packaging process for Python projects by eliminating the need for separate setup.py and setup.cfg files. With Flit, you can manage all relevant configurations within the pyproject.toml file, streamlining development and promoting maintainability by centralizing project metadata, dependencies, and build specifications in one place.

# Setting up env

1. Setting up an conda/mamba environment
```bash
mamba create -n folding python=3.12
mamba activate folding
```

2. Clone the git repo
```bash
git clone
cd prot_fold
```

3. Set up uv env
```bash
pip install uv
uv venv
source .venv/bin/activate
uv pip install esm@git+https://github.com/Biohub/esm.git@c94ed8d
uv pip install -U  torch torchvision --index-url https://download.pytorch.org/whl/cu126
```

4. Install the repo


## Getting Started

To get started with this template, simply 'Use This Template' to create a new repository and start building your project within the `src` directory. Try to open the project in GitHub Codespace, and to run the unit tests using the VS Code Test extension.

## Contributing

This project welcomes contributions and suggestions. For details, visit the repository's [Contributor License Agreement (CLA)](https://cla.opensource.microsoft.com) and [Code of Conduct](https://opensource.microsoft.com/codeofconduct/) pages.
