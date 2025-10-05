import json

#Load data safely from youtube.txt
def load_data():
    try:
        with open('youtube.txt', 'r') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []  # return empty list if file not found or empty


#Save data to youtube.txt
def save_data_helper(videos):
    with open('youtube.txt', 'w') as file:
        json.dump(videos, file, indent=4)  # prettier JSON


#List all videos with formatting
def list_all_videos(videos):
    if not videos:
        print("\nNo videos found. Add some videos first!")
        return

    print("\n" + "*" * 70)
    for index, video in enumerate(videos, start=1):
        print(f"{index}. {video['name']} | Duration: {video['time']}")
    print("*" * 70 + "\n")


#Add a new video
def add_video(videos):
    name = input("Enter video name: ")
    time = input("Enter video time: ")
    videos.append({'name': name, 'time': time})
    save_data_helper(videos)
    print("✅ Video added successfully!")


#Update an existing video
def update_video(videos):
    if not videos:
        print("No videos to update.")
        return

    list_all_videos(videos)
    try:
        index = int(input("Enter the video number to update: "))
        if 1 <= index <= len(videos):
            name = input("Enter the new video name: ")
            time = input("Enter the new video time: ")
            videos[index - 1] = {'name': name, 'time': time}
            save_data_helper(videos)
            print("✅ Video updated successfully!")
        else:
            print("❌ Invalid index selected.")
    except ValueError:
        print("❌ Please enter a valid number.")


#Delete a video
def delete_video(videos):
    if not videos:
        print("No videos to delete.")
        return

    list_all_videos(videos)
    try:
        index = int(input("Enter the video number to delete: "))
        if 1 <= index <= len(videos):
            deleted_video = videos.pop(index - 1)
            save_data_helper(videos)
            print(f"🗑️  '{deleted_video['name']}' deleted successfully!")
        else:
            print("❌ Invalid video index selected.")
    except ValueError:
        print("❌ Please enter a valid number.")


#Main program loop
def main():
    videos = load_data()  # 🔥 Load data at start

    while True:
        print("\nYouTube Manager | Choose an option:")
        print("1. List all videos")
        print("2. Add a YouTube video")
        print("3. Update a YouTube video")
        print("4. Delete a YouTube video")
        print("5. Exit the app")

        choice = input("Enter your choice: ").strip()

        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                print("👋 Exiting YouTube Manager. Goodbye!")
                break
            case _:
                print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
