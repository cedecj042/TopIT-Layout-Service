import os
import logging
import torch
import easyocr
import layoutparser as lp
from huggingface_hub import hf_hub_download

# ------------------------
# Device
# ------------------------
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# ------------------------
# Logging
# ------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

# ------------------------
# Load LayoutParser model
# ------------------------
REPO_ID = "lepuer/layout_parser"
CONFIG_PATH = hf_hub_download(repo_id=REPO_ID, filename="config.yaml")
MODEL_PATH = hf_hub_download(repo_id=REPO_ID, filename="model_final.pth")

DETECTRON_MODEL = lp.Detectron2LayoutModel(
    config_path=CONFIG_PATH,
    model_path=MODEL_PATH,
    extra_config=["MODEL.ROI_HEADS.SCORE_THRESH_TEST", 0.7],
    label_map={
        0: "Caption",
        1: "Code",
        2: "Figures",
        3: "Header",
        4: "Lesson",
        5: "Module",
        6: "Section",
        7: "Subsection",
        8: "Tables",
        9: "Text"
    }
)

# ------------------------
# OCR
# ------------------------
EASY_READER = easyocr.Reader(['en'],gpu=torch.cuda.is_available())
logging.info("Layout Service initialized successfully.")
