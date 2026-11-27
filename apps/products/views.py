from django.views.generic import ListView, DetailView
from django.core.paginator import InvalidPage
from django.http import Http404
from .models import Product, Category, ProductDepartment


class ProductListView(ListView):
    model = Product
    template_name = "pages/products/list.html"
    context_object_name = "products"
    paginate_by = 12

    def get_queryset(self):
        qs = Product.objects.filter(is_active=True).select_related(
            "department", "category__parent"
        )

        # Department filter
        dept_slug = self.request.GET.get("dept", "").strip()
        if dept_slug:
            try:
                dept = ProductDepartment.objects.get(slug=dept_slug, is_active=True)
                qs = qs.filter(department=dept)
            except ProductDepartment.DoesNotExist:
                qs = qs.none()

        # Category filter
        slug = self.request.GET.get("category", "").strip()
        if slug:
            try:
                cat = Category.objects.get(slug=slug, is_active=True)
                if cat.parent is None:
                    qs = qs.filter(category__parent=cat)
                else:
                    qs = qs.filter(category=cat)
            except Category.DoesNotExist:
                qs = qs.none()

        q = self.request.GET.get("q", "").strip()
        if q:
            qs = qs.filter(name__icontains=q)

        rx = self.request.GET.get("rx", "")
        if rx == "1":
            qs = qs.filter(prescription_required=True)
        elif rx == "0":
            qs = qs.filter(prescription_required=False)

        form = self.request.GET.get("form", "").strip()
        if form:
            qs = qs.filter(dosage_form__iexact=form)

        sort = self.request.GET.get("sort", "name")
        qs = qs.order_by("-name" if sort == "name_desc" else "name")

        return qs

    def paginate_queryset(self, queryset, page_size):
        paginator = self.get_paginator(queryset, page_size)
        page_kwarg = self.page_kwarg
        page = self.kwargs.get(page_kwarg) or self.request.GET.get(page_kwarg, 1)

        try:
            page_number = int(page)
        except (TypeError, ValueError):
            page_number = 1

        if page_number < 1:
            page_number = 1
        elif paginator.num_pages and page_number > paginator.num_pages:
            page_number = paginator.num_pages

        try:
            page_obj = paginator.page(page_number)
        except InvalidPage:
            page_obj = paginator.page(1)

        return paginator, page_obj, page_obj.object_list, page_obj.has_other_pages()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["departments"] = ProductDepartment.objects.filter(is_active=True).order_by("order")

        context["root_categories"] = (
            Category.objects
            .filter(is_active=True, parent__isnull=True)
            .prefetch_related("children")
            .order_by("order")
        )

        context["dosage_forms"] = (
            Product.objects
            .filter(is_active=True)
            .exclude(dosage_form="")
            .values_list("dosage_form", flat=True)
            .distinct()
            .order_by("dosage_form")
        )

        context["active_department"] = self.request.GET.get("dept", "")
        context["active_category"]   = self.request.GET.get("category", "")
        context["search_query"]       = self.request.GET.get("q", "")
        context["active_rx"]          = self.request.GET.get("rx", "")
        context["active_form"]        = self.request.GET.get("form", "")
        context["active_sort"]        = self.request.GET.get("sort", "name")

        params = self.request.GET.copy()
        params.pop("page", None)
        context["filter_params"] = params.urlencode()

        context["active_filter_count"] = sum([
            bool(context["active_department"]),
            bool(context["active_category"]),
            bool(context["search_query"]),
            bool(context["active_rx"]),
            bool(context["active_form"]),
        ])

        return context


class ProductDetailView(DetailView):
    model = Product
    template_name = "pages/products/detail.html"
    context_object_name = "product"

    def get_object(self, queryset=None):
        url_slug = self.kwargs.get("slug", "")
        try:
            return Product.objects.get(slug=url_slug, is_active=True)
        except Product.DoesNotExist:
            pass
        try:
            return Product.objects.get(slug_ru=url_slug, is_active=True)
        except Product.DoesNotExist:
            raise Http404(f"No active product found for slug '{url_slug}'")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        product = self.object
        # request.LANGUAGE_CODE is set by SimpleLanguageMiddleware — always reliable
        lang = getattr(self.request, "LANGUAGE_CODE", "ru")

        context["root_categories"] = (
            Category.objects
            .filter(is_active=True, parent__isnull=True)
            .prefetch_related("children")
            .order_by("order")
        )

        context["current_slug"] = product.get_slug_for_lang(lang)
        context["product_url_ru"] = f"/produkty/{product.slug_ru}/"
        context["product_url_en"] = f"/products/{product.slug}/"

        products_label  = "Products"  if lang == "en" else "Продукты"
        home_label      = "Home"      if lang == "en" else "Главная"
        products_url    = "/products/" if lang == "en" else "/produkty/"
        translated_name = product.name_en if (lang == "en" and product.name_en) else product.name
        context["breadcrumbs_product"] = [
            {"label": home_label,     "url": "/"},
            {"label": products_label, "url": products_url},
            {"label": translated_name},
        ]

        return context
