from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Post

class BlogAPITests(APITestCase):
    def setUp(self):
        # Create users
        self.user1 = User.objects.create_user(
            username='user1', email='user1@example.com', password='password123'
        )
        self.user2 = User.objects.create_user(
            username='user2', email='user2@example.com', password='password123'
        )
        
        # Create post for user1
        self.post1 = Post.objects.create(
            title='Post 1',
            content='Content 1',
            category='Tech',
            author=self.user1
        )
        
        # URLs
        self.signin_url = reverse('signin')
        self.token_url = '/api/token/'
        self.posts_url = '/api/posts/'
        self.post_detail_url = f'/api/posts/{self.post1.id}/'

    def test_signin_with_username_and_email(self):
        # Test SignInView with username
        response = self.client.post(self.signin_url, {
            'email': 'user1',
            'password': 'password123'
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)

        # Test SignInView with email
        response = self.client.post(self.signin_url, {
            'email': 'user1@example.com',
            'password': 'password123'
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)

        # Test simplejwt with email
        response = self.client.post(self.token_url, {
            'username': 'user1@example.com',
            'password': 'password123'
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)

    def test_post_creation_requires_auth(self):
        # Unauthenticated request to create post should fail
        response = self.client.post(self.posts_url, {
            'title': 'New Post',
            'content': 'Some content'
        })
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_post_permissions_owner_vs_non_owner(self):
        # Authenticate user2
        self.client.force_authenticate(user=self.user2)
        
        # Try to update user1's post - should be forbidden
        response = self.client.put(self.post_detail_url, {
            'title': 'Updated Post',
            'content': 'Updated content',
            'category': 'Tech'
        })
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
        # Authenticate user1 (owner)
        self.client.force_authenticate(user=self.user1)
        response = self.client.put(self.post_detail_url, {
            'title': 'Updated Post',
            'content': 'Updated content',
            'category': 'Tech'
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Updated Post')
