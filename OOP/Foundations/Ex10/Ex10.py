#Requirements (Final BOSS - Complete Application) - Task: Social Media Platform Backend
"""
Build a simplified social media backend with ALL OOP concepts:

Classes Required (minimum 12):

1. User
- Attributes: id, username, email, password (hashed), bio, profile_pic
- Methods: update_profile(), follow(user), unfollow(user), block(user)

2. Post
- Attributes: id, author, content, timestamp, likes, comments, visibility
- Methods: add_like(), remove_like(), add_comment(), edit(), delete()

3. Comment
- Attributes: id, author, post_id, content, timestamp, likes
- Methods: edit(), delete(), add_like()

4. Message
- Attributes: id, sender, receiver, content, timestamp, is_read
- Methods: mark_as_read(), delete()

5. Conversation
- Attributes: participants, messages
- Methods: send_message(), get_messages(), mark_all_read()

6. Group
- Attributes: id, name, description, members, posts, admins
- Methods: add_member(), remove_member(), post_to_group(), make_admin()

7. Feed
- Methods: get_posts_for_user(), sort_by_relevance(), filter_by_date()

8. Notification
- Attributes: id, user, type, content, timestamp, is_read
- Methods: mark_as_read(), delete()

9. NotificationManager
- Methods: create_notification(), get_unread(), mark_all_read()

10. SearchEngine
- Methods: search_users(), search_posts(), search_hashtags()

11. HashTag
- Attributes: tag, post_count, posts
- Methods: add_post(), get_trending()

12. Platform (Main system)
- Manages all users, posts, groups, messages
- Methods: register_user(), login(), logout(), create_post(), etc.

Features to Implement:
- User registration and login (with password hashing)
- Create, edit, delete posts
- Like and comment on posts
- Follow/unfollow users
- Block users
- Direct messaging
- Group creation and management
- Notifications for likes, comments, follows
- Search functionality
- Trending hashtags
- User feed generation
- Privacy settings (public/private profiles)
- Report system for content moderation

Create a CLI interface to interact with the system:
- Menu-driven
- Login/register
- View feed
- Create post
- Message users
- View notifications
- Search
- Profile management

Test with:
- 50+ users
- 200+ posts
- 100+ comments
- 50+ messages
- 10+ groups
"""
#Test case
'''
# 1. Create platform
platform = SocialMediaPlatform("PyBook")

# 2. Register users
user1 = platform.register_user("alice", "alice@email.com", "SecurePass123")
user2 = platform.register_user("bob", "bob@email.com", "SecurePass456")
# ... register 48 more users

# 3. Login
session = platform.login("alice", "SecurePass123")

# 4. Create posts
post1 = session.create_post("Hello world! #python #coding")
post2 = session.create_post("Learning OOP is fun!")

# 5. Interactions
user2_session = platform.login("bob", "SecurePass456")
user2_session.like_post(post1.id)
'''
