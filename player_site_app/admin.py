from django.contrib import admin
from django import forms
from django.utils.html import format_html
from .models import (
    Player, Char_info, Achivements_database, Achivements_players, Logs,
    Esence_Items_Shop, Esence_Items_Owners, CharBackstory, CharNotes,
    CharacterSpellSlot, CharacterFeature, CharReputation
)


from dm_site_app.models import Items_Active, Spells_Active


class ItemsActiveInline(admin.TabularInline):
    model = Items_Active
    extra = 0
    fields = ('name_cz', 'quantity', 'equip_able', 'is_equipped', 'category', 'cost_gold', 'cost_silver', 'damage', 'armor_class', 'properties')
    show_change_link = True
    verbose_name = "Vlastněný předmět"
    verbose_name_plural = "Vlastněné předměty (Inventář)"


class SpellsActiveInline(admin.TabularInline):
    model = Spells_Active
    extra = 0
    fields = ('name_cz', 'level', 'is_cantrip', 'nauceno', 'vybaveno', 'school', 'casting_time')
    show_change_link = True
    verbose_name = "Aktivní kouzlo / trik"
    verbose_name_plural = "Aktivní kouzla a triky postavy (Spells_Active)"


class CharInfoInline(admin.TabularInline):
    model = Char_info
    extra = 0
    fields = (
        'name', 'status', 'race', 'character_class', 'level',
        'hit_points_current', 'hit_points_max', 'armor_class',
        'dostupne_triky', 'naucena_kouzla', 'vybavena_kouzla'
    )
    show_change_link = True


class AchivementsPlayersForPlayerInline(admin.TabularInline):
    model = Achivements_players
    extra = 0
    fields = ('Achivement', 'char', 'current_value', 'current_status')
    autocomplete_fields = ('Achivement', 'char')
    show_change_link = True
    verbose_name = "Úspěch hráče"
    verbose_name_plural = "Přiřazené úspěchy"


class AchivementsPlayersForDatabaseInline(admin.TabularInline):
    model = Achivements_players
    extra = 0
    fields = ('player', 'char', 'current_value', 'current_status')
    autocomplete_fields = ('player', 'char')
    show_change_link = True
    verbose_name = "Držitel úspěchu"
    verbose_name_plural = "Hráči s tímto úspěchem"


class EsenceItemsOwnersForPlayerInline(admin.TabularInline):
    model = Esence_Items_Owners
    fk_name = 'player'
    extra = 0
    autocomplete_fields = ('item',)
    show_change_link = True
    verbose_name = "Vlastněný esence předmět"
    verbose_name_plural = "Vlastněné esence předměty (Rámečky / Pozadí)"


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('user', 'nickname', 'pin_code', 'active_frame_preview', 'active_name_effect', 'active_name_color', 'temna_esence', 'characters_count', 'achievements_count', 'created_at')
    search_fields = ('user__username', 'user__email', 'nickname', 'pin_code')
    fields = ('user', 'nickname', 'bio', 'temna_esence', 'pin_code', 'active_ramecek', 'active_name_effect', 'active_name_color', 'admin')
    inlines = [CharInfoInline, AchivementsPlayersForPlayerInline, EsenceItemsOwnersForPlayerInline]

    @admin.display(description='Aktivní rámeček')
    def active_frame_preview(self, obj):
        if obj.active_frame_url:
            return format_html(
                '<div style="display: flex; align-items: center; gap: 8px;">'
                '<img src="{}" style="width: 28px; height: 28px; object-fit: contain; vertical-align: middle;" />'
                '<span>{}</span>'
                '</div>',
                obj.active_frame_url,
                obj.active_ramecek.item.name
            )
        return "—"

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        category_map = {
            "active_ramecek": "borders",
            "active_name_effect": "name_effects",
            "active_name_color": "name_colors",
        }
        if db_field.name in category_map:
            object_id = request.resolver_match.kwargs.get('object_id') if request.resolver_match else None
            if object_id:
                kwargs["queryset"] = Esence_Items_Owners.objects.filter(
                    player_id=object_id,
                    item__category=category_map[db_field.name]
                ).select_related('item', 'player')
            else:
                kwargs["queryset"] = Esence_Items_Owners.objects.none()
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

    @admin.display(description='Počet postav')
    def characters_count(self, obj):
        return obj.characters.count()

    @admin.display(description='Počet úspěchů')
    def achievements_count(self, obj):
        return obj.achivements.count()


class CharInfoAdminForm(forms.ModelForm):
    saving_throws = forms.MultipleChoiceField(
        choices=Char_info.saving_throw_choices,
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label="Záchranné hody"
    )
    skills = forms.MultipleChoiceField(
        choices=Char_info.skill_choices,
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label="Dovednosti"
    )

    class Meta:
        model = Char_info
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            if self.instance.saving_throws:
                self.initial['saving_throws'] = self.instance.saving_throws_list
            if self.instance.skills:
                self.initial['skills'] = self.instance.skills_list

    def clean_saving_throws(self):
        data = self.cleaned_data.get('saving_throws')
        return list(data) if data else []

    def clean_skills(self):
        data = self.cleaned_data.get('skills')
        return list(data) if data else []


class CharacterSpellSlotInline(admin.TabularInline):
    model = CharacterSpellSlot
    extra = 0
    fields = ('level', 'current_slots', 'max_slots')
    verbose_name = "Pozice pro kouzla"
    verbose_name_plural = "Volné pozice pro kouzla (Spell Sloty)"


class CharacterFeatureInline(admin.StackedInline):
    model = CharacterFeature
    extra = 0
    fields = ('title', 'source', 'description')
    verbose_name = "Schopnost a rys"
    verbose_name_plural = "Schopnosti a rysy"


@admin.register(Char_info)
class CharInfoAdmin(admin.ModelAdmin):
    form = CharInfoAdminForm
    list_display = (
        'avatar_preview',
        'name',
        'status',
        'player',
        'is_public',
        'character_class',
        'race',
        'level',
        'dostupne_triky',
        'naucena_kouzla',
        'vybavena_kouzla',
        'spells_capacity_status',
        'items_count',
        'hit_points_current',
        'hit_points_max',
        'armor_class',
        'initiative',
        'proficiency_bonus',
        'inspiration',
    )
    list_editable = ('status', 'dostupne_triky', 'naucena_kouzla', 'vybavena_kouzla')
    list_filter = ('is_public', 'character_class', 'race', 'level', 'inspiration', 'player')
    search_fields = ('name', 'status', 'player__user__username', 'player__nickname')
    ordering = ('-level', 'name')
    inlines = [ItemsActiveInline, SpellsActiveInline, CharacterSpellSlotInline, CharacterFeatureInline]

    @admin.display(description='Stav kouzel (Aktivní / Limit)')
    def spells_capacity_status(self, obj):
        c_curr = obj.active_cantrips_learned_count
        c_max = obj.dostupne_triky or 0
        s_curr = obj.active_spells_learned_count
        s_max = obj.naucena_kouzla or 0
        e_curr = obj.active_spells_equipped_count
        e_max = obj.vybavena_kouzla or 0

        over = obj.is_any_spell_limit_exceeded
        color = '#ef4444' if over else '#10b981'
        warn = '⚠️ ' if over else ''
        return format_html(
            '<span style="color: {}; font-weight: 700; white-space: nowrap;">'
            '{}Triky: {}/{} | Kouzla: {}/{} | Vybaveno: {}/{}'
            '</span>',
            color, warn, c_curr, c_max, s_curr, s_max, e_curr, e_max
        )

    @admin.display(description='Avatar')
    def avatar_preview(self, obj):
        if obj.frame_url:
            return format_html(
                '<div style="position: relative; width: 36px; height: 36px; display: inline-flex; align-items: center; justify-content: center;">'
                '<img src="{}" style="width: 36px; height: 36px; border-radius: 50%; object-fit: cover; border: 1px solid #d4af37;" />'
                '<img src="{}" style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 48px; height: 48px; pointer-events: none; object-fit: contain;" />'
                '</div>',
                obj.profile_image_url,
                obj.frame_url
            )
        return format_html(
            '<img src="{}" style="width: 36px; height: 36px; border-radius: 50%; object-fit: cover; border: 1px solid #d4af37;" />',
            obj.profile_image_url
        )

    @admin.display(description='Předměty')
    def items_count(self, obj):
        return sum(max(1, i.quantity or 1) for i in obj.items.all())

    fieldsets = (
        ('Hráč a identita postavy', {
            'fields': (
                'player',
                ('name', 'status'),
                ('active_name_effect', 'active_name_color'),
                ('character_class', 'level'),
                ('image', 'image_url'),
                ('race', 'background', 'alignment'),
                ('experience_points', 'is_public'),
            ),
        }),
        ('Deník hrdiny & Bojové statistiky', {
            'fields': (
                ('hit_points_current', 'hit_points_max'),
                ('armor_class', 'speed', 'initiative'),
                ('hit_dice', 'proficiency_bonus', 'passive_perception'),
                'inspiration',
            ),
        }),
        ('Kapacita kouzel a triků (propojeno se Spells_Active)', {
            'fields': (
                ('dostupne_triky', 'naucena_kouzla', 'vybavena_kouzla'),
            ),
        }),
        ('Záchranné hody, Dovednosti & Zdatnosti', {
            'fields': (
                'saving_throws',
                'skills',
                'proficiencies',
            ),
        }),
        ('Základní vlastnosti (Ability Scores)', {
            'fields': (
                ('strength', 'dexterity', 'constitution'),
                ('intelligence', 'wisdom', 'charisma'),
            ),
        }),
    )


@admin.register(CharacterSpellSlot)
class CharacterSpellSlotAdmin(admin.ModelAdmin):
    list_display = ('character', 'level', 'current_slots', 'max_slots')
    list_filter = ('level', 'character')
    search_fields = ('character__name',)
    ordering = ('character', 'level')


@admin.register(CharacterFeature)
class CharacterFeatureAdmin(admin.ModelAdmin):
    list_display = ('title', 'character', 'source', 'created_at')
    list_filter = ('source', 'character')
    search_fields = ('title', 'description', 'character__name')
    ordering = ('character', 'title')


@admin.register(Achivements_database)
class AchivementsDatabaseAdmin(admin.ModelAdmin):
    list_display = (
        'icon_preview',
        'name',
        'description',
        'one_time_earn',
        'bronze_value',
        'silver_value',
        'gold_value',
        'platinum_value',
        'emerald_value',
        'diamond_value',
    )
    list_editable = ('one_time_earn',)
    list_filter = ('one_time_earn',)
    search_fields = ('name', 'description')
    ordering = ('name',)
    inlines = [AchivementsPlayersForDatabaseInline]
    fieldsets = (
        ('Základní informace o achivementu', {
            'fields': (
                ('name', 'image'),
                'description',
                'one_time_earn',
            ),
        }),
        ('Hodnoty pro získání achivementu', {
            'fields': (
                ('bronze_value', 'silver_value', 'gold_value'),
                ('platinum_value', 'emerald_value', 'diamond_value'),
            ),
        }),
    )

    def icon_preview(self, obj):
        url = obj.display_icon_url
        if url:
            return format_html('<img src="{}" style="width: 32px; height: 32px; object-fit: contain; border-radius: 4px;" alt="ikona" />', url)
        return "-"
    icon_preview.short_description = "Ikona"


@admin.register(Achivements_players)
class AchivementsPlayersAdmin(admin.ModelAdmin):
    list_display = (
        'player',
        'char',
        'Achivement',
        'current_value',
        'status_badge',
        'tier_progress',
        'latest_obtained_milestone',
    )
    list_filter = ('current_status', 'Achivement', 'player')
    search_fields = (
        'player__nickname',
        'player__user__username',
        'char__name',
        'Achivement__name',
    )
    autocomplete_fields = ('player', 'char', 'Achivement')
    ordering = ('-current_value', 'Achivement')
    list_per_page = 25
    readonly_fields = ('status_badge', 'tier_progress')

    fieldsets = (
        ('Přiřazení hráče a postavy', {
            'fields': (
                ('player', 'char'),
            ),
        }),
        ('Úspěch a aktuální postup', {
            'fields': (
                'Achivement',
                ('current_value', 'current_status'),
                ('status_badge', 'tier_progress'),
            ),
        }),
        ('Historie milníků (data získání)', {
            'classes': ('collapse',),
            'description': 'Datumy jsou automaticky aktualizovány při dosažení dané hodnoty, lze je však v případě potřeby upravit i ručně.',
            'fields': (
                ('bronze_obtained_date', 'silver_obtained_date'),
                ('gold_obtained_date', 'platinum_obtained_date'),
                ('emerald_obtained_date', 'diamond_obtained_date'),
            ),
        }),
    )

    @admin.display(description='Aktuální status', ordering='current_status')
    def status_badge(self, obj):
        if not obj.current_status:
            return format_html(
                '<span style="background: #4b5563; color: #f3f4f6; padding: 3px 8px; border-radius: 10px; font-size: 11px; font-weight: 600;">{}</span>',
                'Zatím nezískáno'
            )

        styles = {
            'bronze': ('#cd7f32', '#ffffff', '🥉 Bronze'),
            'silver': ('#9ca3af', '#111827', '🥈 Silver'),
            'gold': ('#eab308', '#111827', '🥇 Gold'),
            'platinum': ('#06b6d4', '#ffffff', '💠 Platinum'),
            'emerald': ('#10b981', '#ffffff', '💚 Emerald'),
            'diamond': ('#8b5cf6', '#ffffff', '💎 Diamond'),
        }
        bg, fg, label = styles.get(obj.current_status, ('#6b7280', '#ffffff', obj.get_current_status_display()))
        return format_html(
            '<span style="background-color: {}; color: {}; padding: 3px 10px; border-radius: 10px; font-size: 11px; font-weight: 700; display: inline-block;">{}</span>',
            bg, fg, label
        )

    @admin.display(description='Cíl / Pokrok')
    def tier_progress(self, obj):
        if not obj.Achivement:
            return "—"

        def format_num(val):
            if val is None:
                return "0"
            try:
                f_val = float(val)
                if f_val.is_integer():
                    return str(int(f_val))
                return f"{f_val:g}"
            except (ValueError, TypeError):
                return str(val)

        ach = obj.Achivement
        if getattr(ach, 'one_time_earn', False):
            if obj.current_status:
                return format_html(
                    '<span style="color: #10b981; font-weight: bold; font-size: 11px;">{}</span>',
                    '⚡ Jednorázový (Splněno)'
                )
            return format_html(
                '<span style="color: #fbbf24; font-weight: bold; font-size: 11px;">⚡ Jednorázový ({} / {})</span>',
                format_num(obj.current_value), format_num(ach.bronze_value or 1)
            )
        tiers = [
            ('Bronze', ach.bronze_value),
            ('Silver', ach.silver_value),
            ('Gold', ach.gold_value),
            ('Platinum', ach.platinum_value),
            ('Emerald', ach.emerald_value),
            ('Diamond', ach.diamond_value),
        ]

        next_tier = None
        for name, val in tiers:
            if val is not None and val > 0 and obj.current_value < val:
                next_tier = (name, val)
                break

        if next_tier:
            pct = min(100, max(0, int((obj.current_value / next_tier[1]) * 100)))
            return format_html(
                '<div style="min-width: 130px;">'
                '<div style="font-size: 11px; margin-bottom: 2px; color: #ddd;">Další: <b>{}</b> ({} / {})</div>'
                '<div style="background: #374151; border-radius: 4px; height: 7px; overflow: hidden; border: 1px solid #4b5563;">'
                '<div style="background: linear-gradient(90deg, #3b82f6, #10b981); width: {}%; height: 100%;"></div>'
                '</div>'
                '</div>',
                next_tier[0], format_num(obj.current_value), format_num(next_tier[1]), pct
            )
        elif obj.current_status == 'diamond':
            return format_html(
                '<span style="color: #10b981; font-weight: bold; font-size: 11px;">{}</span>',
                '✓ Maximální úroveň'
            )
        return format_html('<span style="color: #9ca3af; font-size: 11px;">{} bodů</span>', format_num(obj.current_value))

    @admin.display(description='Poslední milník')
    def latest_obtained_milestone(self, obj):
        milestones = [
            (obj.diamond_obtained_date, '💎 Diamond'),
            (obj.emerald_obtained_date, '💚 Emerald'),
            (obj.platinum_obtained_date, '💠 Platinum'),
            (obj.gold_obtained_date, '🥇 Gold'),
            (obj.silver_obtained_date, '🥈 Silver'),
            (obj.bronze_obtained_date, '🥉 Bronze'),
        ]
        for dt, label in milestones:
            if dt:
                return format_html(
                    '<span style="font-size: 11px;"><b>{}</b><br><span style="color: #9ca3af;">{}</span></span>',
                    label, dt.strftime("%d.%m.%Y %H:%M")
                )
        return format_html('<span style="color: #6b7280; font-size: 11px;">{}</span>', '—')


@admin.register(Logs)
class LogsAdmin(admin.ModelAdmin):
    list_display = ('player', 'character', 'message', 'value', 'created_at')
    search_fields = ('player__user__username', 'player__nickname', 'character__name', 'message')
    list_filter = ('created_at', 'player', 'character')
    ordering = ('-created_at', '-id')
    list_per_page = 50
    readonly_fields = ('created_at',)
    fieldsets = (
        ('Základní informace o logu', {
            'fields': (
                ('player', 'character'),
                ('message', 'value'),
                'created_at',
            ),
        }),
    )

@admin.register(Esence_Items_Shop)
class Esence_Items_ShopAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'rarity', 'cost', 'css_class', 'image_preview')
    list_filter = ('rarity', 'category')
    search_fields = ('name', 'css_class')

    @admin.display(description='Náhled')
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width: 44px; height: 44px; object-fit: contain; background: #16121f; border-radius: 6px; padding: 2px; border: 1px solid #4a3b63;" />',
                obj.image.url
            )
        return "—"


@admin.register(Esence_Items_Owners)
class Esence_Items_OwnersAdmin(admin.ModelAdmin):
    list_display = ('player', 'item', 'item_category', 'item_cost', 'item_preview')
    list_filter = ('item__category', 'player')
    search_fields = ('player__nickname', 'player__user__username', 'item__name')
    autocomplete_fields = ('player', 'item')

    @admin.display(description='Kategorie')
    def item_category(self, obj):
        return obj.item.get_category_display() if obj.item else "—"

    @admin.display(description='Cena')
    def item_cost(self, obj):
        return f"{obj.item.cost} TE" if obj.item else "—"

    @admin.display(description='Náhled')
    def item_preview(self, obj):
        if obj.item and obj.item.image:
            return format_html(
                '<img src="{}" style="width: 44px; height: 44px; object-fit: contain; background: #16121f; border-radius: 6px; padding: 2px; border: 1px solid #4a3b63;" />',
                obj.item.image.url
            )
        return "—"


@admin.register(CharBackstory)
class CharBackstoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'character', 'player', 'public', 'created_at')
    list_filter = ('public', 'character')
    search_fields = ('title', 'backstory', 'character__name', 'player__nickname')
    list_editable = ('public',)


@admin.register(CharNotes)
class CharNotesAdmin(admin.ModelAdmin):
    list_display = ('title', 'character', 'player', 'is_favorite', 'updated_at')
    list_filter = ('is_favorite', 'character')
    search_fields = ('title', 'note', 'character__name', 'player__nickname')
    list_editable = ('is_favorite',)


@admin.register(CharReputation)
class CharReputationAdmin(admin.ModelAdmin):
    list_display = ('author_char', 'target_char', 'rating_badge', 'short_opinion', 'updated_at')
    list_filter = ('rating', 'author_char', 'target_char')
    search_fields = ('author_char__name', 'target_char__name', 'opinion')
    autocomplete_fields = ('author_char', 'target_char')
    ordering = ('-updated_at',)

    @admin.display(description='Hodnocení', ordering='rating')
    def rating_badge(self, obj):
        return format_html(
            '<span style="background: rgba(15,23,42,0.85); border: 1px solid {0}; color: {0}; padding: 3px 9px; border-radius: 12px; font-weight: 700; white-space: nowrap;">'
            '{1} {2}/10 &bull; {3}'
            '</span>',
            obj.tier_color, obj.tier_emoji, obj.rating, obj.tier_label
        )

    @admin.display(description='Názor postavy')
    def short_opinion(self, obj):
        if not obj.opinion:
            return "—"
        return (obj.opinion[:80] + "…") if len(obj.opinion) > 80 else obj.opinion
