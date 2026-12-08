from django.contrib import admin
from import_export import resources
from import_export.admin import ExportMixin
from .models import Service, Booking, Review

class BookingResource(resources.ModelResource):
    class Meta:
        model = Booking
        fields = ('id', 'user__username', 'service__name', 'booking_date', 'status', 'created_at')

class ServiceResource(resources.ModelResource):
    class Meta:
        model = Service
        fields = ('id', 'name', 'price', 'created_at')

@admin.register(Booking)
class BookingAdmin(ExportMixin, admin.ModelAdmin):
    resource_class = BookingResource
    list_display = ('id', 'user', 'service', 'booking_date', 'status')

@admin.register(Service)
class ServiceAdmin(ExportMixin, admin.ModelAdmin):
    resource_class = ServiceResource
    list_display = ('id', 'name', 'price')

admin.site.register(Review)