from django.contrib import admin
from recipe.models import Recipe, RecipeItem

# 요리 레시피 관리자 등록
admin.site.register(Recipe)

# 요리별 식재료 관리자 등록
admin.site.register(RecipeItem)