from django.db import models
class Expense(models.Model):
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    date = models.DateField()
    class Meta:
        ordering = ["-date", "-id"]
    def __str__(self):
        return f"{self.category} - ₹{self.amount}"
