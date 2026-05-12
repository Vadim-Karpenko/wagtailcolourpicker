from django.urls import reverse, path, include
from django.utils.html import format_html
from django.utils.translation import gettext as _

from wagtail.admin.rich_text.editors.draftail import features as draftail_features
from wagtail import hooks

from wagtailcolourpicker.conf import get_setting
from wagtailcolourpicker.utils.colour import register_all_colour_features


@hooks.register('register_admin_urls')
def register_admin_urls():
    from wagtailcolourpicker import urls
    return [
        path('wagtailcolourpicker/', include((urls, 'wagtailcolourpicker'))),
    ]


@hooks.register('insert_editor_js')
def insert_editor_js():
    chooser_url = reverse('wagtailcolourpicker:chooser')
    js_includes = format_html(
        "<script>window.chooserUrls = window.chooserUrls || {{}}; window.chooserUrls.combinedColourChooser = '{0}';</script>",
        chooser_url,
    )
    return js_includes


@hooks.register('register_rich_text_features')
def register_textcolour_feature(features):
    # register all colour features
    register_all_colour_features(features, style_type='text')
    register_all_colour_features(features, style_type='background')
    #

    combined_control = {
        'type': 'TEXTANDBACKGROUNDCOLOUR',
        'icon': get_setting('ICON'),
        'description': _('Text and Background Colour'),
    }

    features.register_editor_plugin(
        'draftail',
        'textandbackgroundcolour',
        draftail_features.EntityFeature(
            combined_control,
            js=[
                'colourpicker/js/chooser.js',
                'colourpicker/js/combinedcolourpicker.js',
            ],
            css={
                'all': ['colourpicker/css/colourpicker.css'],
            }
        )
    )

    features.default_features.append('textandbackgroundcolour')
