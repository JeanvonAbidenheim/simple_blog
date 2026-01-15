from storage import load_posts, save_posts

class Blog:
    def __init__(self):
        self.posts = load_posts()

    def get_posts(self):
        return self.posts
    
    def add_posts(self, title, content):
        new_id = 1
        if self.posts:
            new_id = self.posts[-1]["id"] + 1

        new_post = {
            "id": new_id,
            "title": title,
            "content": content
        }

        self.posts.append(new_post)
        save_posts(self.posts)