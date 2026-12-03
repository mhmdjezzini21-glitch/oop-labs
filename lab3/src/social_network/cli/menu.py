"""Console UI. Contains no domain logic — only orchestrates the domain."""
from social_network.domain.content import Post
from social_network.domain.exceptions import SocialNetworkError
from social_network.domain.platform import SocialNetwork
from social_network.domain.users import ContactInfo, Credentials, User

DEMO_START_TIME = 0


class SocialNetworkCLI:
    def __init__(self, network: SocialNetwork):
        self.network = network
        self._next_post_id = 1

    def run(self) -> None:
        actions = {
            "1": self.create_user,
            "2": self.list_users,
            "3": self.create_post,
            "4": self.create_group,
            "0": self.exit_app,
        }
        while True:
            self._print_menu()
            choice = input("Choose: ").strip()
            handler = actions.get(choice)
            if handler is None:
                print("Unknown option.")
                continue
            try:
                handler()
            except SocialNetworkError as err:
                print(f"Domain error: {err}")

    def create_user(self) -> None:
        username = input("Username: ").strip()
        email = input("Email: ").strip()
        password = input("Password: ")
        country = input("Country: ").strip()
        city = input("City: ").strip()
        
        credentials = Credentials(email=email, password_hash=password, salt="demo")
        contact = ContactInfo(email=email, phone="", country=country, city=city)
        user = User(username, credentials, contact)
        self.network.register(user)
        print(f"User '{username}' created successfully.")

    def list_users(self) -> None:
        users = self.network.users.all()
        if not users:
            print("No users yet.")
            return
        for user in users:
            print(f"- {user.username} ({user.contact.email})")

    def create_post(self) -> None:
        if not self.network.users.all():
            print("Create a user first!")
            return
        username = input("Author username: ").strip()
        try:
            author = self.network.users.find(username)
        except SocialNetworkError as err:
            print(err)
            return
            
        text = input("Post text: ").strip()
        post = Post(self._next_post_id, author, text, DEMO_START_TIME)
        self._next_post_id += 1
        
        # FIX: Ensure posts are saved to the user if the attribute exists
        if hasattr(author, "posts"):
            author.posts.append(post)
            
        self.network.search.index_post(post)
        print(f"Post #{post.post_id} published by {author.username}")

    def create_group(self) -> None:
        if not self.network.users.all():
            print("Create a user first!")
            return
        owner_name = input("Owner username: ").strip()
        try:
            owner = self.network.users.find(owner_name)
        except SocialNetworkError as err:
            print(err)
            return
            
        group_name = input("Group name: ").strip()
        self.network.create_group(group_name, owner)
        print(f"Group '{group_name}' created by {owner.username}.")

    def exit_app(self) -> None:
        print("Goodbye!")
        raise SystemExit(0)

    @staticmethod
    def _print_menu() -> None:
        print("\n=== Social Network ===")
        print("1) Create user")
        print("2) List users")
        print("3) Create post")
        print("4) Create group")
        print("0) Exit")
        print("======================")


def main() -> None:
    network = SocialNetwork(name="MyNetwork")
    app = SocialNetworkCLI(network)
    app.run()


if __name__ == "__main__":
    main()