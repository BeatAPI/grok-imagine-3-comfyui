"""ComfyUI custom nodes for Grok Imagine 3 via BeatAPI (grok-imagine-video-1.5)."""
from __future__ import annotations

from typing import Any, Dict, Tuple

from .beatapi_client import (
    DEFAULT_MODEL,
    extract_media_url,
    resolve_model,
    submit_and_poll,
    tensor_to_png_bytes,
    upload_png_bytes,
)

MODELS = ["grok-imagine-video-1.5"]
RESOLUTIONS = ["480p","720p","1080p"]
ASPECT_RATIOS = ["1:1","16:9","9:16","3:2","2:3","auto"]


class BeatAPIGrokImagine3VideoNode:
    """Generate Grok Imagine 3 video on BeatAPI (text, first/last frame, or multimodal references)."""

    CATEGORY = "BeatAPI/Grok Imagine 3"
    RETURN_TYPES = ("STRING", "STRING")
    RETURN_NAMES = ("video_url", "task_id")
    FUNCTION = "generate"

    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Any]:
        return {
            "required": {
                "prompt": ("STRING", {"multiline": True, "default": ""}),
                "model": (MODELS, {"default": DEFAULT_MODEL}),
                "duration": ("INT", {"default": 8, "min": 1, "max": 15, "step": 1}),
                "resolution": (RESOLUTIONS, {"default": "720p"}),
                "aspect_ratio": (ASPECT_RATIOS, {"default": "16:9"}),
            },
            "optional": {
                "api_key": ("STRING", {"default": "", "multiline": False}),
                "custom_model_override": ("STRING", {"default": ""}),
                "first_frame": ("IMAGE",),
                
                
                
                "reference_image_url": ("STRING", {"default": ""}),
                
                
                
                "poll_timeout": ("INT", {"default": 600, "min": 30, "max": 1800}),
            },
        }

    def generate(
        self,
        prompt: str,
        model: str,
        duration: int,
        resolution: str,
        aspect_ratio: str,
        api_key: str = "",
        custom_model_override: str = "",
        first_frame: Any = None,
        
        
        
        reference_image_url: str = "",
        
        
        
        poll_timeout: int = 600,
    ) -> Tuple[str, str]:
        chosen_model = resolve_model(custom_model_override or model)
        payload: Dict[str, Any] = {
            "model": chosen_model,
            "prompt": prompt,
            "duration": int(duration),
            "resolution": resolution,
        }
        
        

        has_ref_media = bool(reference_image_url.strip())
        if has_ref_media:
            ref_imgs = []
            if first_frame is not None:
                ref_imgs.append(upload_png_bytes(tensor_to_png_bytes(first_frame), api_key))
            if reference_image_url.strip():
                ref_imgs.append(reference_image_url.strip())
            if ref_imgs:
                payload["reference_images"] = ref_imgs
            
            
            
            if aspect_ratio:
                payload["aspect_ratio"] = aspect_ratio
        elif first_frame is not None:
            imgs = [upload_png_bytes(tensor_to_png_bytes(first_frame), api_key)]
            
            payload["images"] = imgs
            
        else:
            payload["aspect_ratio"] = aspect_ratio

        task = submit_and_poll(payload, api_key=api_key, poll_timeout=poll_timeout)
        return (extract_media_url(task), str(task["id"]))


class BeatAPIGrokImagine3VideoSaver:
    """Download a BeatAPI generated video_url to disk (zero extra dependencies)."""

    CATEGORY = "BeatAPI/Grok Imagine 3"
    RETURN_TYPES = ("STRING", "INT")
    RETURN_NAMES = ("file_path", "bytes_written")
    FUNCTION = "save_video"
    OUTPUT_NODE = True

    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Any]:
        return {
            "required": {
                "video_url": ("STRING", {"forceInput": True}),
                "filename_prefix": ("STRING", {"default": "beatapi_grok_imagine_3"}),
                "output_dir": ("STRING", {"default": "output"}),
            },
            "optional": {
                "timeout_seconds": ("INT", {"default": 120, "min": 15, "max": 600}),
            },
        }

    def save_video(
        self,
        video_url: str,
        filename_prefix: str = "beatapi_grok_imagine_3",
        output_dir: str = "output",
        timeout_seconds: int = 120,
    ) -> Tuple[str, int]:
        import pathlib
        import time
        import urllib.request

        safe_prefix = "".join(ch if ch.isalnum() or ch in ("-", "_") else "_" for ch in filename_prefix).strip("_") or "beatapi_video"
        dest_dir = pathlib.Path(output_dir)
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest = dest_dir / f"{safe_prefix}_{int(time.time())}.mp4"
        req = urllib.request.Request(video_url, headers={"User-Agent": "beatapi-comfyui/1.1.0"})
        with urllib.request.urlopen(req, timeout=int(timeout_seconds)) as resp:
            data = resp.read()
        dest.write_bytes(data)
        return (str(dest.resolve()), len(data))


NODE_CLASS_MAPPINGS = {
    "BeatAPIGrokImagine3VideoNode": BeatAPIGrokImagine3VideoNode,
    "BeatAPIGrokImagine3VideoSaver": BeatAPIGrokImagine3VideoSaver,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "BeatAPIGrokImagine3VideoNode": "BeatAPI Grok Imagine 3 Video (grok-imagine-video-1.5)",
    "BeatAPIGrokImagine3VideoSaver": "BeatAPI Grok Imagine 3 Save Video (MP4)",
}
