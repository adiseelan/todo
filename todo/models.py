from django.db import models

# =============================================
# Model = Database Table
# Oru Task-ku enna columns vendum?
# title    -> Task name
# done     -> Complete aachaa illaya?
# created  -> Eppo create pannanga?
# =============================================

class Task(models.Model):
    title   = models.CharField(max_length=200)   # Task name
    done    = models.BooleanField(default=False)  # Complete aachaa? Default: No
    created = models.DateTimeField(auto_now_add=True)  # Auto save time

    def __str__(self):
        return self.title  # Admin panel-la task name show aagum

    class Meta:
        ordering = ['-created']  # Latest task first show aagum
