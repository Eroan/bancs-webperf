<div class="html-block">
{$sub_menu_item.text|regex_replace:'/(<img\b(?![^>]*\sloading=)[^>]*?)\s*(\/?>)/i':'$1 loading="lazy"$2' nofilter}
</div>
