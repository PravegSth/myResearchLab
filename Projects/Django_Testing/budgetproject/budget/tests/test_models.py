from django.test import TestCase
from budget.models import Project, Category, Expense

class ProductTest(TestCase):
    def setUp(self):
        self.project1 = Project.objects.create(name='project 1', budget=10000)
        self.category1 = Category.objects.create(project=self.project1, name='development')


    def test_slug(self):
        slug = self.project1.slug
        self.assertEquals(slug, 'project-1')


    def test_budget_left(self):
        expense1 = Expense(project=self.project1, title='share', amount=2000, category=self.category1)
        expense1.save()
        # expense1 = Expense.objects.create(project=self.project1, title='share', amount=2000, category=self.category1)
        # expense2 = Expense.objects.create(project=self.project1, title='share', amount=2000, category=self.category1)
        budget = self.project1.budget_left
        self.assertEquals(budget, 6000)


    def test_transaction(self):
        expense1 = Expense.objects.create(project=self.project1, title='share', amount=2000, category=self.category1)
        expense2 = Expense.objects.create(project=self.project1, title='share', amount=2000, category=self.category1)
        transaction = self.project1.total_transactions
        self.assertEquals(transaction, 2)


    def test_absolute_url(self):
        urll = self.project1.get_absolute_url()
        self.assertEquals(urll, '/project-1')