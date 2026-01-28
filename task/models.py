from django.db import models

# Create your models here.
# TANLASH = [
#     ('kunlik', 'Kunlik'),
#     ('haftalik', 'Haftalik'),
#     ('oylik', 'Oylik'),
# ]
class Todo(models.Model):
    name=models.CharField(max_length=250)
    dec=models.CharField(max_length=400)
    is_done = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # tanlash=models.CharField(
    #     max_length=8,
    #     choices=TANLASH,
    #     default='kunlik',
    # )