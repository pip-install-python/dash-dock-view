# Quick Command Reference

## Development

| Command | Description |
|---------|-------------|
| `npm install` | Install JavaScript dependencies |
| `pip install -r requirements.txt` | Install Python dependencies |
| `pip install -e .` | Install package in development mode |
| `npm run build` | Full build (JS + Python wrappers) |
| `npm run build:js` | Build JavaScript bundle only |
| `npm run build:backends` | Generate Python wrappers only |
| `npm start` | Start Webpack dev server |
| `python app.py` | Run demo application |
| `python usage.py` | Run simple usage example |

## Testing

| Command | Description |
|---------|-------------|
| `pytest tests/` | Run all tests |
| `pytest tests/test_usage.py -v` | Run specific test file |
| `pytest --cov=dash_dock_view` | Run with coverage |

## Building & Publishing

| Command | Description |
|---------|-------------|
| `python setup.py sdist` | Build source distribution |
| `python setup.py bdist_wheel` | Build wheel |
| `python setup.py sdist bdist_wheel` | Build both |
| `twine check dist/*` | Verify package |
| `twine upload dist/*` | Upload to PyPI |
| `twine upload --repository testpypi dist/*` | Upload to TestPyPI |

## Git

| Command | Description |
|---------|-------------|
| `git status` | Check changes |
| `git add .` | Stage all changes |
| `git commit -m "message"` | Commit |
| `git push origin main` | Push to remote |
| `git tag v1.0.0` | Create version tag |
| `git push --tags` | Push tags |

## Cleanup

| Command | Description |
|---------|-------------|
| `rm -rf node_modules` | Remove node dependencies |
| `rm -rf build dist *.egg-info` | Remove build artifacts |
| `find . -name "__pycache__" -exec rm -rf {} +` | Remove Python cache |
| `find . -name "*.pyc" -delete` | Remove .pyc files |

## Debugging

| Command | Description |
|---------|-------------|
| `npm run build:js -- --mode development` | Build with source maps |
| `python -c "import dash_dock_view; print(dash_dock_view.__version__)"` | Check version |

## Common Workflows

### Fresh Build

```bash
rm -rf node_modules build dist *.egg-info
npm install
npm run build
pip install -e .
```

### Release New Version

```bash
# 1. Update versions
# Edit: package.json, package-info.json, dash_dock_view/package-info.json

# 2. Update changelog
# Edit: CHANGELOG.md

# 3. Build
npm run build
python setup.py sdist bdist_wheel

# 4. Test locally
pip install dist/dash_dock_view-*.whl
python usage.py

# 5. Upload
twine upload dist/*

# 6. Tag
git add .
git commit -m "Release v1.0.0"
git tag v1.0.0
git push origin main --tags
```