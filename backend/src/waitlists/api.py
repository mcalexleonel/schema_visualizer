from typing import List

from django.shortcuts import get_object_or_404

from ninja import Router

from .models import WaitlistEntry
from .schemas import (
    WaitlistEntryCreateSchema, 
    WaitlistEntryListSchema, 
    WaitlistEntryDetailSchema,
    ErrorWaitlistEntryCreateSchema,
    WaitlistEntryUpdateSchema
)


router = Router()

# /api/waitlists/
@router.get("", response=List[WaitlistEntryListSchema])
def list_wailist_entries(request):
    return WaitlistEntry.objects.all()


@router.get("{entry_id}/", response=WaitlistEntryDetailSchema)
def get_wailist_entry(request, entry_id:int):
    obj = get_object_or_404(WaitlistEntry, id=entry_id)
    return obj