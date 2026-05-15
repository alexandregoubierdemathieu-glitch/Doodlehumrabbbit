import fal_client
import httpx
import os
import sys

OUTPUT_PATH = "/home/user/Desktop/elephant_rose_balancoire.png"

PROMPT = (
    "A candid action shot photograph of an adorable pink elephant swinging on a playground swing, "
    "joyful expression, ears flapping in the wind, motion blur on the swing chains, "
    "golden hour lighting, shallow depth of field, photorealistic, DSLR style, "
    "lush green park background"
)

def on_queue_update(update):
    if isinstance(update, fal_client.InProgress):
        for log in update.logs:
            print(f"[LOG] {log['message']}")

def main():
    fal_key = os.environ.get("FAL_KEY")
    if not fal_key:
        print("Erreur : la variable d'environnement FAL_KEY n'est pas définie.")
        print("Définissez-la avec : export FAL_KEY=<votre_clé>")
        sys.exit(1)

    print("Génération de l'image en cours...")
    result = fal_client.subscribe(
        "fal-ai/flux/dev",
        arguments={
            "prompt": PROMPT,
            "image_size": "landscape_4_3",
            "num_inference_steps": 28,
            "guidance_scale": 3.5,
            "num_images": 1,
            "enable_safety_checker": True,
        },
        with_logs=True,
        on_queue_update=on_queue_update,
    )

    image_url = result["images"][0]["url"]
    print(f"Image générée : {image_url}")

    print(f"Téléchargement vers {OUTPUT_PATH}...")
    with httpx.Client() as client:
        response = client.get(image_url, timeout=60)
        response.raise_for_status()
        with open(OUTPUT_PATH, "wb") as f:
            f.write(response.content)

    print(f"Image sauvegardée sur le Bureau : {OUTPUT_PATH}")

if __name__ == "__main__":
    main()
