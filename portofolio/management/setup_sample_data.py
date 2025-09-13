from django.core.management.base import BaseCommand
from portofolio.models import Project, Skill, Experience
from datetime import date

class Command(BaseCommand):
    help = 'Setup sample data for portfolio'

    def handle(self, *args, **options):
        # Sample Projects
        Project.objects.create(
            title="E-Commerce Website",
            description="Full-stack e-commerce platform with Django and React",
            tech_stack="Django, React, PostgreSQL, Redis",
            github_url="https://github.com/username/ecommerce",
            featured=True
        )
        
        Project.objects.create(
            title="Task Management App",
            description="Real-time task management with WebSocket integration",
            tech_stack="Django Channels, Vue.js, Docker",
            github_url="https://github.com/username/taskapp",
            featured=True
        )
        
        # Sample Skills
        skills_data = [
            ("Python", "backend", 90, "🐍"),
            ("Django", "backend", 85, "🎸"),
            ("JavaScript", "frontend", 80, "⚡"),
            ("React", "frontend", 75, "⚛️"),
            ("PostgreSQL", "database", 70, "🐘"),
            ("Docker", "tools", 65, "🐳"),
        ]
        
        for name, category, proficiency, icon in skills_data:
            Skill.objects.create(
                name=name,
                category=category,
                proficiency=proficiency,
                icon=icon
            )
        
        # Sample Experience
        Experience.objects.create(
            company="Tech Startup",
            position="Full Stack Developer",
            description="Developed web applications using Django and React",
            start_date=date(2023, 1, 1),
            current=True
        )
        
        self.stdout.write(
            self.style.SUCCESS('Successfully created sample data!')
        )