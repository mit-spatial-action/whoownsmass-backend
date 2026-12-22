from django.contrib import admin
from .models import (
    MetaCorp,
    Municipality,
    ZipCode,
    BlockGroup,
    Tract,
    ParcelPoint,
    Address,
    Site,
    Company,
    Owner,
    SiteToOwner,
    Role,
    Officer,
    OfficerToRole,
)

@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    raw_id_fields = ["parcel"]

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    raw_id_fields = ["address", "metacorp"]

@admin.register(OfficerToRole)
class OfficerToRoleAdmin(admin.ModelAdmin):
    raw_id_fields = ["officer", "role"]

@admin.register(Officer)
class OfficerAdmin(admin.ModelAdmin):
    raw_id_fields = ["roles", "company", "address", "metacorp"]

@admin.register(Owner)
class OwnerAdmin(admin.ModelAdmin):
    raw_id_fields = ["address", "metacorp", "company", "site"]

@admin.register(Site)
class SiteAdmin(admin.ModelAdmin):
    raw_id_fields = ["address", "muni"]

@admin.register(SiteToOwner)
class SiteToOwnerAdmin(admin.ModelAdmin):
    raw_id_fields = ["site", "owner"]

@admin.register(ParcelPoint)
class ParcelPointAdmin(admin.ModelAdmin):
    raw_id_fields = ["muni", "block_group", "tract"]

admin.site.register(MetaCorp)
admin.site.register(Municipality)
admin.site.register(ZipCode)
admin.site.register(BlockGroup)
admin.site.register(Tract)
admin.site.register(Role)