from django.contrib.auth.tokens import PasswordResetTokenGenerator
import six

# TO DO: replace with a better token generator // https://stackoverflow.com/questions/49131866/django-rest-framework-password-reset-token-generator

class accountActivationTokenGenerator(PasswordResetTokenGenerator):
    def _make_hash_value(self, user, timestamp):
        return six.text_type(user.pk)+six.text_type(timestamp)+six.text_type(user.is_active)

account_activation_token = accountActivationTokenGenerator()

class activationTokenGenerator(PasswordResetTokenGenerator):
    def _make_hash_value(self, user, timestamp):
        return six.text_type(user.pk)+six.text_type(timestamp)+six.text_type(user.is_deactivated)

activation_token = activationTokenGenerator()