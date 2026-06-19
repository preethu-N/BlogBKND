from django.apps import AppConfig


class BlogappConfig(AppConfig):
    name = 'blogapp'

    def ready(self):
        import sys
        if 'runserver' in sys.argv:
            try:
                from django.contrib.auth.models import User
                from posts.models import Post

                # 1. Create Default Users (if not exists)
                authors_info = {
                    'elena': ('elena@echoblog.com', 'Elena Vance'),
                    'marcus': ('marcus@echoblog.com', 'Marcus Aurelius'),
                    'sarah': ('sarah@echoblog.com', 'Sarah Jenkins'),
                    'david': ('david@echoblog.com', 'David Thorne'),
                    'clara': ('clara@echoblog.com', 'Clara Croft'),
                    'austin': ('austin@echoblog.com', 'Austin Kleon'),
                    'alex': ('alex@echoblog.com', 'Alex Morgan'),
                }
                
                users = {}
                for username, (email, full_name) in authors_info.items():
                    u = User.objects.filter(username=username).first()
                    if not u:
                        u = User.objects.create_user(
                            username=username,
                            email=email,
                            password='password'
                        )
                    users[username] = u

                # 2. Seed Default Posts (if empty)
                if Post.objects.count() == 0:
                    default_posts = [
                        {
                            "category": "Writing",
                            "title": "The Art of Mindful Writing: Finding Your Voice in a Noisy World",
                            "image": "https://images.unsplash.com/photo-1455390582262-044cdead277a?w=800",
                            "author": "alex",
                            "content": "Mindful writing is the practice of expressing thoughts clearly, deliberately, and with full presence. In our fast-paced digital world, content is often produced solely for SEO or quick clicks. But writing that truly resonates comes from a place of deep reflection. To find your voice, you must silence the inner critic, log off from social media, and write without worrying about external validation. When you focus entirely on the message and the audience, your writing gains a natural clarity and weight that stands out."
                        },
                        {
                            "category": "Productivity",
                            "title": "Why Silence Is the Most Underrated Productivity Tool",
                            "image": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=800",
                            "author": "elena",
                            "content": "In a world that never stops talking, silence has become a rare commodity. We are bombarded with notifications, messages, meetings, and background chatter. But cognitive science shows that true focus requires uninterrupted quiet. When we allow ourselves to sit in silence, our brains enter a state of deep processing, allowing us to connect ideas, solve hard problems, and reduce mental fatigue. Designing a workspace that prioritizes silent blocks of time can double your output while keeping you calm."
                        },
                        {
                            "category": "Business",
                            "title": "Building in Public: What Six Months Taught Me",
                            "image": "https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=800",
                            "author": "marcus",
                            "content": "Six months ago, I decided to share every step of my startup journey online. I shared the wins, the code commits, the customer acquisition struggles, and the revenue figures. Here is what I learned: First, vulnerability builds trust. Customers don't just buy your product; they buy your story. Second, public accountability is the ultimate motivator. Knowing that thousands of people are watching your weekly updates keeps you from slacking off. Third, feedback loops are incredibly fast. Building in public is not just marketing; it is active user research."
                        },
                        {
                            "category": "Books",
                            "title": "The Reading Diet: How I Consume 50 Books",
                            "image": "https://images.unsplash.com/photo-1506880018603-83d5b814b5a6?w=800",
                            "author": "sarah",
                            "content": "The secret to reading 50 books a year is simple: read consistently, not quickly. A reading diet is about quality, variety, and structure. I divide my reading into three buckets: philosophy & history in the morning, business & technical books during work blocks, and fiction before bed. By replacing just 30 minutes of daily social media scrolling with reading, you can finish a book a week. Don't worry about speed-reading; focus on absorption, reflection, and notes."
                        },
                        {
                            "category": "Writing",
                            "title": "The Slow Morning Manifesto",
                            "image": "https://images.unsplash.com/photo-1519681393784-d120267933ba?w=800",
                            "author": "david",
                            "content": "Most productivity advice urges you to wake up at 5:00 AM and start working immediately. I propose the opposite: the slow morning. By spending the first two hours of your day away from screens, exercising, journaling, and enjoying a slow cup of coffee, you build a reserve of mental peace. This calm foundation prevents the mid-day anxiety and keeps you focused on your highest-leverage tasks rather than reacting to other people's emergencies."
                        },
                        {
                            "category": "Design",
                            "title": "Design Thinking Is Not a Process",
                            "image": "https://images.unsplash.com/photo-1581291518633-83b4ebd1d83e?w=800",
                            "author": "clara",
                            "content": "Design thinking has been commercialized as a rigid 5-step workshop with sticky notes. But real design is messy, circular, and highly empathetic. It is about understanding the user's hidden frustrations and prototyping solutions rapidly. Instead of following a strict framework, designers must cultivate curiosity, tolerate ambiguity, and be willing to throw away their favorite ideas if the data shows they don't work."
                        },
                        {
                            "category": "Creativity",
                            "title": "On Finishing Things",
                            "image": "https://images.unsplash.com/photo-1488190211105-8b0e65b80b4e?w=800",
                            "author": "austin",
                            "content": "Starting is easy. The rush of a new project, a clean codebase, or a blank page is intoxicating. But the middle is hard, and the end is painful. True success belongs to those who finish. Finishing requires discipline, saying no to new ideas, and accepting that the final product won't be perfect. A finished project that is 80% perfect is infinitely better than a 100% perfect idea that sits in your draft folder."
                        }
                    ]

                    for p_data in default_posts:
                        Post.objects.create(
                            title=p_data["title"],
                            content=p_data["content"],
                            category=p_data["category"],
                            image=p_data["image"],
                            author=users[p_data["author"]]
                        )
                    print("--- Default posts seeded successfully ---")

            except Exception as e:
                print("Seeding error:", e)
