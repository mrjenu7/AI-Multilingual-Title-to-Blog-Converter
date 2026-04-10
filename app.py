from llm_service import generate_blog

print("✍️🌍 AI Blog Generator")

while True:

    title = input("\nEnter blog title (or 'exit'): ")

    if title.lower() == "exit":
        
        break

    blog = generate_blog(title)

    print("\n📝 Generated Blog:\n")
    print(blog)