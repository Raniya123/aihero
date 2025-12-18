import frontmatter

# Example 1: Load and read a markdown file with frontmatter
print("=" * 50)
print("Example 1: Loading frontmatter from a file")
print("=" * 50)

with open('example.md', 'r', encoding='utf-8') as f:
    post = frontmatter.load(f)

# Access metadata
print(f"Title: {post.metadata['title']}")
print(f"Author: {post.metadata['author']}")
print(f"Date: {post.metadata['date']}")
print(f"Tags: {post.metadata['tags']}")
print(f"Difficulty: {post.metadata['difficulty']}")

print("\n" + "=" * 50)
print("Content (without frontmatter):")
print("=" * 50)
print(post.content)

# Example 2: Access metadata using dictionary syntax
print("\n" + "=" * 50)
print("Example 2: Alternative ways to access metadata")
print("=" * 50)

# You can also use the post object like a dictionary
print(f"Title (alt): {post['title']}")
print(f"Tags (alt): {post['tags']}")

# Example 3: Create frontmatter programmatically
print("\n" + "=" * 50)
print("Example 3: Creating frontmatter programmatically")
print("=" * 50)

new_post = frontmatter.Post("This is the markdown content of my new post.")
new_post['title'] = "My New Post"
new_post['category'] = "Tutorial"
new_post['published'] = True

print(frontmatter.dumps(new_post))

# Example 4: Modify existing frontmatter
print("\n" + "=" * 50)
print("Example 4: Modifying existing frontmatter")
print("=" * 50)

post['difficulty'] = 'intermediate'
post['tags'].append('python')

print(f"Updated difficulty: {post['difficulty']}")
print(f"Updated tags: {post['tags']}")

# Save the modified post
with open('example_modified.md', 'w', encoding='utf-8') as f:
    frontmatter.dump(post, f)

print("\nModified post saved to example_modified.md")
