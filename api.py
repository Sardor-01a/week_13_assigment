import requests

url = "https://coffee.alexflipnote.dev/random.json"

def get_user_input():
    try:
        count = int(input("How many coffee images do you want? "))
        if count < 1:
            print("Please enter 1 or more.")
            return get_user_input()
        return count
    except ValueError:
        print("Please enter a valid number.")
        return get_user_input()

def fetch_coffee_image():
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return data["file"]
    except requests.exceptions.RequestException:
        print("No internet connection or API is not working.")
        return None
    except KeyError:
        print("Unexpected JSON format received.")
        return None

def get_coffee_images(count):
    images = []
    for _ in range(count):
        image_url = fetch_coffee_image()
        if image_url:
            images.append(image_url)
    return images

def display_results(images):
    print("\nYour Coffee Images:")
    for i, url in enumerate(images, start=1):
        print(f"{i}. {url}")

def main():
    count = get_user_input()
    images = get_coffee_images(count)
    display_results(images)

if __name__ == "__main__":
    main()
