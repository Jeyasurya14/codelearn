import asyncio
from app.database import SessionLocal
from app.models import ProgrammingLanguage, Framework, LanguageSection, SectionContent, User
from app.security import get_password_hash

def seed_data():
    db = SessionLocal()
    
    # 1. Create Admin User
    admin_email = "admin@codelearn.com"
    if not db.query(User).filter(User.email == admin_email).first():
        admin = User(
            email=admin_email,
            username="admin",
            password_hash=get_password_hash("admin123"),
            full_name="System Admin",
            role="admin",
            is_active=True,
            is_verified=True
        )
        db.add(admin)
        print("Admin user created.")

    # 2. Create Programming Languages
    languages = [
        {
            "name": "Python",
            "slug": "python",
            "description": "A powerful, easy-to-learn programming language used for web dev, AI, and more.",
            "difficulty_level": "beginner",
            "sections": [
                {
                    "title": "Introduction to Python",
                    "slug": "intro-python",
                    "content": "Python is a high-level, interpreted programming language known for its readability."
                },
                {
                    "title": "Variables and Data Types",
                    "slug": "variables",
                    "content": "Variables are containers for storing data values. Python has no command for declaring a variable."
                }
            ]
        },
        {
            "name": "JavaScript",
            "slug": "javascript",
            "description": "The programming language of the Web.",
            "difficulty_level": "beginner",
            "sections": [
                 {
                    "title": "Introduction to JS",
                    "slug": "intro-js",
                    "content": "JavaScript is the world's most popular programming language."
                }
            ]
        }
    ]

    for lang_data in languages:
        if not db.query(ProgrammingLanguage).filter(ProgrammingLanguage.slug == lang_data["slug"]).first():
            lang = ProgrammingLanguage(
                name=lang_data["name"],
                slug=lang_data["slug"],
                description=lang_data["description"],
                difficulty_level=lang_data["difficulty_level"]
            )
            db.add(lang)
            db.commit() # Commit to get ID
            
            for section_data in lang_data["sections"]:
                section = LanguageSection(
                    language_id=lang.id,
                    title=section_data["title"],
                    slug=section_data["slug"],
                    description=section_data["content"][:100]
                )
                db.add(section)
                db.commit()
                
                content = SectionContent(
                    section_id=section.id,
                    content=section_data["content"],
                    content_type="text"
                )
                db.add(content)
            print(f"Language {lang.name} created.")

    db.commit()
    db.close()

if __name__ == "__main__":
    seed_data()
