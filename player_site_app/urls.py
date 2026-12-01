from django.urls import path
from . import views

app_name = 'player_site_app'

urlpatterns = [
    # Autentizace
    path('', views.index, name='index'),
    path('login/', views.index, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # 1. char_over_view..html a poznámky
    path('postava/', views.char_overview, name='char_overview_active'),
    path('postava/<int:char_id>/', views.char_overview, name='char_overview'),
    path('postava/stav/', views.update_char_status, name='update_char_status'),
    path('postava/zmenit-obrazek/', views.upload_char_avatar, name='upload_char_avatar'),
    path('postava/poznamka/pridat/', views.add_char_note, name='add_char_note'),
    path('postava/poznamka/smazat/<int:note_id>/', views.delete_char_note, name='delete_char_note'),
    path('postava/poznamka/oblibene/<int:note_id>/', views.toggle_favorite_note, name='toggle_favorite_note'),

    # 2. inv.html
    path('inventar/', views.inv_view, name='inv'),
    path('inventar/<int:char_id>/', views.inv_view, name='inv_detail'),
    path('inventar/odebrat/<int:item_id>/', views.remove_inv_item, name='remove_inv_item'),
    path('inventar/nasadit/<int:item_id>/', views.toggle_equip_inv_item, name='toggle_equip_inv_item'),

    # 3. char_schopnosti.html
    path('schopnosti/', views.char_schopnosti_view, name='char_schopnosti'),
    path('schopnosti/<int:char_id>/', views.char_schopnosti_view, name='char_schopnosti_detail'),
    path('schopnosti/naucit/', views.toggle_learn_spell, name='toggle_learn_spell'),
    path('schopnosti/vybavit/', views.toggle_equip_spell, name='toggle_equip_spell'),

    # 4. char_roleplay.html a backstory
    path('roleplay/', views.char_roleplay_view, name='char_roleplay'),
    path('roleplay/<int:char_id>/', views.char_roleplay_view, name='char_roleplay_detail'),
    path('roleplay/backstory/pridat/', views.add_char_backstory, name='add_char_backstory'),
    path('roleplay/backstory/smazat/<int:backstory_id>/', views.delete_char_backstory, name='delete_char_backstory'),
    path('roleplay/backstory/zverejnit/<int:backstory_id>/', views.toggle_public_backstory, name='toggle_public_backstory'),

    # 4b. Reputace a vztahy v družině (reputace.html)
    path('reputace/', views.reputace_view, name='reputace'),
    path('reputace/<int:char_id>/', views.reputace_view, name='reputace_detail'),
    path('reputace/ulozit/', views.save_reputation_view, name='save_reputation'),
    path('reputace/smazat/', views.delete_reputation_view, name='delete_reputation'),

    # 5. char_achivements.html
    path('achievements/', views.char_achivements_view, name='char_achivements'),
    path('achievements/<int:char_id>/', views.char_achivements_view, name='char_achivements_detail'),

    # 6. char_stats_detail.html
    path('statistiky/', views.char_stats_detail_view, name='char_stats_detail'),
    path('statistiky/<int:char_id>/', views.char_stats_detail_view, name='char_stats_detail_detail'),

    # 7. kronika.html & kronika_detail.html
    path('kronika/', views.kronika_view, name='kronika'),
    path('kronika/<int:entry_id>/', views.kronika_detail_view, name='kronika_detail'),

    # 8. prehled_postav.html & všechny postavy družiny (all_chars) & DM správa
    path('prehled-postav/', views.prehled_postav, name='prehled_postav'),
    path('postava/viditelnost/', views.toggle_char_visibility, name='toggle_char_visibility'),
    path('postava/vytvorit/', views.create_character, name='create_character'),
    path('druzina/', views.all_chars_view, name='all_chars'),
    path('druzina/<int:char_id>/', views.all_chars_detail_view, name='all_chars_detail'),

    # 9. stream.html
    path('stream/', views.stream_view, name='stream'),

    # 10. dungeon_shop.html
    path('dungeon-shop/', views.dungeon_shop_view, name='dungeon_shop'),
    path('dungeon-shop/inventar/', views.dungeon_shop_inv_view, name='dungeon_shop_inv'),
    path('esence_buy/', views.esence_buy, name='esence_buy'),
    path('use_treasure/', views.use_treasure, name='use_treasure'),
    path('reforge_tresure/', views.reforge_tresure, name='reforge_tresure'),
    path('reforge_treasure/', views.reforge_treasure, name='reforge_treasure'),
    path('equip_frame/', views.equip_frame, name='equip_frame'),
    path('equip_icon/', views.equip_icon, name='equip_icon'),
    path('equip_name_effect/', views.equip_name_effect, name='equip_name_effect'),
    path('equip_name_color/', views.equip_name_color, name='equip_name_color'),

    # 11. Nastavení hráče (nastaveni.html)
    path('nastaveni/', views.nastaveni_view, name='nastaveni'),
]
