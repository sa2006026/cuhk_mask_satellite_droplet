# Project Structure Reorganization

## Summary of Changes

The Satellite_droplet mask_grouping project has been reorganized for better maintainability and clarity.

## New Directory Structure

```
mask_grouping/
├── app.py                    # Main Flask application
├── start_server.py           # Alternative server starter
├── quick_setup.sh            # Quick setup script
├── README.md                 # Main documentation
├── requirements.txt          # -> configs/requirements.txt (symlink)
├── setup.sh                  # -> scripts/setup.sh (symlink)
├── activate_env.sh           # -> scripts/activate_env.sh (symlink)
├── src/                      # Core source code
│   └── mask_grouping/
├── static/                   # Web interface files
├── model/                    # SAM models (vit_b, vit_l, vit_h)
├── mask_env/                 # Virtual environment
├── configs/                  # Configuration files
│   ├── requirements.txt
│   ├── pyproject.toml
│   ├── sam_config.py
│   ├── docker-compose.yml
│   └── Dockerfile
├── scripts/                  # Utility scripts
│   ├── setup.sh
│   ├── activate_env.sh
│   ├── run_low_gpu_usage.sh
│   └── run_with_performance.sh
├── benchmarks/               # Performance testing
│   ├── performance_benchmark.py
│   ├── simple_performance_comparison.py
│   ├── create_performance_chart.py
│   ├── create_simple_benchmark.py
│   ├── simple_gpu_check.py
│   └── benchmark_results_*.json
├── examples/                 # Usage examples
│   ├── run_satellite_analysis.py
│   └── run_satellite_analysis_pytorch.py
└── docs/                     # Documentation
    ├── README.md
    ├── INSTALL.md
    ├── GPU_USAGE_GUIDE.md
    ├── ONNX_README.md
    ├── onnx_issues_analysis.md
    └── performance_analysis.md
```

## File Movements

### Documentation (`docs/`)
- `README.md` → `docs/README.md` (detailed docs)
- `INSTALL.md` → `docs/INSTALL.md`
- `GPU_USAGE_GUIDE.md` → `docs/GPU_USAGE_GUIDE.md`
- `ONNX_README.md` → `docs/ONNX_README.md`
- `onnx_issues_analysis.md` → `docs/onnx_issues_analysis.md`
- `performance_analysis.md` → `docs/performance_analysis.md`

### Scripts (`scripts/`)
- `setup.sh` → `scripts/setup.sh`
- `activate_env.sh` → `scripts/activate_env.sh`
- `run_low_gpu_usage.sh` → `scripts/run_low_gpu_usage.sh`
- `run_with_performance.sh` → `scripts/run_with_performance.sh`

### Configuration (`configs/`)
- `sam_config.py` → `configs/sam_config.py`
- `pyproject.toml` → `configs/pyproject.toml`
- `requirements.txt` → `configs/requirements.txt`
- `docker-compose.yml` → `configs/docker-compose.yml`
- `Dockerfile` → `configs/Dockerfile`

### Benchmarks (`benchmarks/`)
- `performance_benchmark.py` → `benchmarks/performance_benchmark.py`
- `simple_performance_comparison.py` → `benchmarks/simple_performance_comparison.py`
- `create_performance_chart.py` → `benchmarks/create_performance_chart.py`
- `create_simple_benchmark.py` → `benchmarks/create_simple_benchmark.py`
- `simple_gpu_check.py` → `benchmarks/simple_gpu_check.py`
- `benchmark_results_*.json` → `benchmarks/benchmark_results_*.json`

### Examples (`examples/`)
- `run_satellite_analysis.py` → `examples/run_satellite_analysis.py`
- `run_satellite_analysis_pytorch.py` → `examples/run_satellite_analysis_pytorch.py`

## New Files Created

1. **`README.md`** (new main README with quick start guide)
2. **`quick_setup.sh`** (convenient setup script)
3. **Symbolic links** for frequently accessed files:
   - `requirements.txt` → `configs/requirements.txt`
   - `setup.sh` → `scripts/setup.sh`
   - `activate_env.sh` → `scripts/activate_env.sh`

## Updated Files

1. **`.gitignore`** - Added patterns for benchmark results
2. **`STRUCTURE_CHANGES.md`** - This documentation file

## Benefits of New Structure

1. **Clear Separation of Concerns**:
   - Configuration files are in `configs/`
   - Documentation is in `docs/`
   - Utility scripts are in `scripts/`
   - Performance testing is in `benchmarks/`
   - Usage examples are in `examples/`

2. **Easier Navigation**:
   - Main application files (`app.py`, `start_server.py`) remain in root
   - Core source code remains in `src/`
   - Models remain in `model/`

3. **Backward Compatibility**:
   - Symbolic links maintain access to frequently used files
   - All import paths continue to work
   - Virtual environment location unchanged

4. **Better Maintainability**:
   - Related files are grouped together
   - Documentation is centralized
   - Configuration is separated from code

## Usage After Reorganization

All existing commands continue to work:

```bash
# Quick setup
./quick_setup.sh

# Activate environment (multiple ways)
source mask_env/bin/activate
./activate_env.sh
./scripts/activate_env.sh

# Start server
python app.py
python start_server.py

# Run benchmarks
python benchmarks/performance_benchmark.py

# Run examples
python examples/run_satellite_analysis.py

# Access documentation
cat docs/README.md
cat docs/INSTALL.md
```

## Verification

✅ All imports work correctly
✅ Virtual environment functions properly
✅ Symbolic links provide easy access
✅ Quick setup script works
✅ Main application can be started
✅ Project structure is clean and organized
