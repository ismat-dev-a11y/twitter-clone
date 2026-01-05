from django.db.models import Q

def annotate_unread_count(user, conversations):
    for conv in conversations:
        conv.unread_count = conv.messages.filter(
            Q(sender=conv.user1 if user == conv.user2 else conv.user2),
            is_read=False
        ).count()
    return conversations
