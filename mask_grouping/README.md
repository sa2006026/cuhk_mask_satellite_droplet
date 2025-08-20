# Satellite Droplet - Mask Grouping Server

A powerful Flask web application for image segmentation and mask analysis using Facebook's Segment Anything Model (SAM) with support for multiple backends including PyTorch, ONNX, and TensorRT.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- NVIDIA GPU (recommended for TensorRT)
- CUDA 11.8+ (for GPU acceleration)
- 8GB+ RAM (16GB+ recommended)

### Installation
```bash
# Activate the virtual environment
source mask_env/bin/activate
# Or use the activation script
./scripts/activate_env.sh

# Start the server
python app.py
```

### Access the Application
Open http://localhost:5003 in your browser

## 📁 Project Structure

```
mask_grouping/
├── app.py                    # Main Flask application
├── start_server.py           # Alternative server starter
├── src/                      # Core application source code
│   └── mask_grouping/
├── static/                   # Web interface files
├── model/                    # SAM model files (vit_b, vit_l, vit_h)
├── configs/                  # Configuration files
│   ├── requirements.txt
│   ├── pyproject.toml
│   ├── sam_config.py
│   ├── docker-compose.yml
│   └── Dockerfile
├── scripts/                  # Utility and setup scripts
│   ├── setup.sh
│   ├── activate_env.sh
│   └── run_*.sh
├── benchmarks/              # Performance testing and analysis
│   ├── performance_benchmark.py
│   ├── simple_performance_comparison.py
│   └── benchmark_results_*.json
├── examples/                # Example usage scripts
│   ├── run_satellite_analysis.py
│   └── run_satellite_analysis_pytorch.py
├── docs/                    # Documentation
│   ├── README.md           # Detailed documentation
│   ├── INSTALL.md
│   ├── GPU_USAGE_GUIDE.md
│   ├── ONNX_README.md
│   └── performance_analysis.md
└── mask_env/               # Python virtual environment
```

## 🔧 Backend Configuration

The server supports three backends with automatic fallback:

### PyTorch Backend (Default)
```bash
export SAM_BACKEND=pytorch
python app.py
```
- ✅ Most reliable and accurate
- ✅ Generates 2500-3000 high-quality masks
- ⚠️ Slower inference (~130s for large images)

### ONNX Backend
```bash
export SAM_BACKEND=onnx
python app.py
```
- ✅ 2-3x faster than PyTorch
- ✅ Cross-platform compatibility

### TensorRT Backend (Fastest)
```bash
export SAM_BACKEND=tensorrt
python app.py
```
- 🚀 3-5x faster than PyTorch
- 🚀 Optimized for NVIDIA GPUs

## 📊 Analysis Modes

1. **Droplet Analysis** - Basic droplet counting and size analysis
2. **Huge Droplet Analysis** - Enhanced analysis with crop_n_layers=3
3. **Satellite Droplet Analysis** - Advanced K-means clustering
4. **Multiple Object Overlap Analysis** - Comprehensive overlap detection

## 🛠️ Development

### Setup Development Environment
```bash
./scripts/setup.sh
```

### Run Benchmarks
```bash
python benchmarks/performance_benchmark.py
```

### Run Examples
```bash
python examples/run_satellite_analysis.py
```

## 📚 Documentation

For detailed documentation, see the `docs/` directory:
- [Installation Guide](docs/INSTALL.md)
- [GPU Usage Guide](docs/GPU_USAGE_GUIDE.md)
- [ONNX Setup](docs/ONNX_README.md)
- [Performance Analysis](docs/performance_analysis.md)

## 🐳 Docker Deployment

```bash
# Using Docker Compose
docker-compose -f configs/docker-compose.yml up

# Using Dockerfile
docker build -f configs/Dockerfile -t mask-grouping-server .
docker run -p 5003:5003 --gpus all mask-grouping-server
```

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- [Segment Anything Model (SAM)](https://github.com/facebookresearch/segment-anything) by Meta AI
- [ONNX Runtime](https://onnxruntime.ai/) for cross-platform inference
- [TensorRT](https://developer.nvidia.com/tensorrt) for GPU optimization
