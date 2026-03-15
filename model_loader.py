import torch
import torchvision.models as models
from torchvision.models import ResNet18_Weights

def load_model():
    weights = ResNet18_Weights.DEFAULT
    model = models.resnet18(weights=weights)
    model.eval()
    return model