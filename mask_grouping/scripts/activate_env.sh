#!/bin/bash
# Activation script for Satellite_droplet mask_grouping virtual environment

echo "🚀 Activating Mask Grouping Virtual Environment"
echo "=============================================="

# Navigate to project directory
cd "$(dirname "$0")"

# Activate virtual environment
source mask_env/bin/activate

# Display environment info
echo "✅ Virtual environment activated: mask_env"
echo "📍 Project directory: $(pwd)"
echo "🐍 Python version: $(python --version)"
echo "📦 Pip version: $(pip --version | cut -d' ' -f1-2)"

# Check GPU availability
echo ""
echo "🖥️ GPU Status:"
python -c "
import torch
cuda_available = torch.cuda.is_available()
print(f'   CUDA available: {cuda_available}')
if cuda_available:
    print(f'   GPU devices: {torch.cuda.device_count()}')
    print(f'   Current device: {torch.cuda.get_device_name(0)}')
else:
    print('   No GPU available - will use CPU mode')
"

echo ""
echo "🎯 Usage:"
echo "   ./run_server.sh                 # Start the server with auto backend"
echo "   SAM_BACKEND=pytorch python app.py   # Start with PyTorch backend"
echo "   SAM_BACKEND=onnx python app.py      # Start with ONNX backend"
echo "   SAM_BACKEND=tensorrt python app.py  # Start with TensorRT backend"
echo ""
echo "📖 For more info, see README.md"
echo "🌐 Server will be available at: http://localhost:5003"
echo ""
