import replicate
# Reemplaza la sección de OpenCV por esto:
output = replicate.run(
    "jagilley/controlnet-lineart:435061a1b5a4c1e26740464bf786efdfa9cb3a3ac48a22156dd4c92884a416b5",
    input={
        "image": open("tu_imagen_temporal.jpg", "rb"),
        "prompt": "coloring book page, clean lineart, white background, black lines",
        "a_prompt": "best quality, extremely detailed",
        "n_prompt": "longbody, lowres, bad anatomy, bad hands, missing fingers, color, shading"
    }
)