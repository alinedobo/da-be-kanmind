from rest_framework import serializers
from user_auth_app.models import UserProfile
from django.contrib.auth.models import User

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['fullname']

class RegistrationSerializer(serializers.ModelSerializer):
    repeated_password = serializers.CharField(write_only=True)
    # fullname = serializers.CharField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'repeated_password']

    def save(self):
        pw = self.validated_data['password']
        repeated_pw = self.validated_data['password']

        if pw != repeated_pw:
            raise serializers.ValidationError({'error': "passwords don't match"})

        if User.objects.filter(email=self.validated_data['email']).exists():
                    raise serializers.ValidationError('Email already exists')

        account = User(email=self.validated_data['email'], username=self.validated_data['username'])
        account.set_password(pw)
        account.save()
        return account