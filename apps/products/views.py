from django.views.generic import ListView, DetailView
from django.core.paginator import InvalidPage
from django.http import Http404
from django.utils.translation import get_language
from .models import Product, Category


class ProductListView(ListView):
    model = Product
    template_name = "pages/products/list.html"
    context_object_name = "products"
    paginate_by = 12

    def get_queryset(self):
        qs = Product.objects.filter(is_active=True).select_related("category__parent")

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
        """Yanlış page dəyərini sıfırla — 404 əvəzinə 1-ci səhifəyə keç."""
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

        context["active_category"] = self.request.GET.get("category", "")
        context["search_query"]    = self.request.GET.get("q", "")
        context["active_rx"]       = self.request.GET.get("rx", "")
        context["active_form"]     = self.request.GET.get("form", "")
        context["active_sort"]     = self.request.GET.get("sort", "name")

        params = self.request.GET.copy()
        params.pop("page", None)
        context["filter_params"] = params.urlencode()

        context["active_filter_count"] = sum([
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
        """
        Look up the product by either its EN slug or its RU slug.

        URL pattern: /mehsullar/<slug>/
        The same URL namespace serves both languages (no language prefix).
        When the active language is 'ru', product cards link using slug_ru;
        when 'en', they link using slug (the EN slug).
        This view accepts both so that:
          - bookmarked / directly-typed URLs always work
          - the language switcher can redirect back to the same path safely
        """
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
        lang = (get_language() or "ru")[:2]

        context["root_categories"] = (
            Category.objects
            .filter(is_active=True, parent__isnull=True)
            .prefetch_related("children")
            .order_by("order")
        )

        # Current-language slug (used in canonical link / breadcrumb)
        context["current_slug"] = product.get_slug_for_lang(lang)

        # Alternate-language URL — used by the language switcher so it lands
        # on the same product page in the other language.
        alt_lang = "en" if lang == "ru" else "ru"
        alt_slug = product.get_slug_for_lang(alt_lang)
        context["product_url_ru"] = f"/mehsullar/{product.slug_ru}/"
        context["product_url_en"] = f"/mehsullar/{product.slug}/"

        # Override breadcrumb: replace raw slug with the translated product name
        products_label = "Products" if lang == "en" else "Продукты"
        home_label = "Home" if lang == "en" else "Главная"
        translated_name = product.name_en if (lang == "en" and product.name_en) else product.name
        context["breadcrumbs_product"] = [
            {"label": home_label, "url": "/"},
            {"label": products_label, "url": "/mehsullar/"},
            {"label": translated_name},
        ]

        return context
