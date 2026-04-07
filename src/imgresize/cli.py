from PIL import Image, ImageOps
from pathlib import Path
import typer
from typing import Annotated

app = typer.Typer()

class ImgResizeError(Exception):
    pass

help_text = "Scale images."

@app.callback(invoke_without_command = True, help = help_text)
def resize_image(input: Annotated[Path, typer.Option("-i", "--input", exists=True, dir_okay=False)],
         output: Annotated[Path, typer.Option("-o", "--output", exists=False, dir_okay=False)],
         scale: Annotated[float | None, typer.Option("-s", "--scale", min = 0., max = 1., help = "scale factor between 0 and 1")] = None,
         new_width: Annotated[int | None, typer.Option("-w", "--width", max = 2000, help = "new width of the image")] = None,
         new_height: Annotated[int | None, typer.Option("-h", "--height", max = 2000, help = "new height of the image")] = None):
    
    strategy = "scale"
    
    if not scale:
        if not new_width or not new_height:
            raise ImgResizeError("Please set either 'scale' or 'width' together with 'height'. Aborting.")
        else:
            strategy = "new"
            
    # open
    img = Image.open(input)
    
    # Normalize orientation using EXIF
    img = ImageOps.exif_transpose(img)
    
    if strategy == "scale":
        new_size = (int(img.width * scale), int(img.height * scale))
    elif strategy == "new":
        new_size = (new_width, new_height)
    else:
        raise ImgResizeError(f"Unknown strategy: {strategy}")

    scaled = img.resize(new_size, Image.Resampling.LANCZOS)
    
    scaled.save(output)
        
def cli():
    app()