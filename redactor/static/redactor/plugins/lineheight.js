(function($R)
{
  $R.add('plugin', 'lineheight', {
    translations: {
      en: {
        "lineheight": "lineheight",
        "remove-lineheight":  "Remove Lineheight"
      }
    },
    init: function(app)
    {
      this.app = app;
      this.opts = app.opts;
      this.lang = app.lang;
      this.inline = app.inline;
      this.toolbar = app.toolbar;

            // local
            this.fontweights = (this.opts.fontweights) ? this.opts.fontweights : ['1', '1.1', '1.2', '1.3', '1.4', '1.5', '1.6', '1.7', '1.8'];
          },
        // public
        start: function()
        {
          var dropdown = {};
          for (var i = 0; i < this.fontweights.length; i++)
          {
           var font = this.fontweights[i];
           dropdown[i] = {
            title: font.replace(/'/g, ''),
            api: 'plugin.lineheight.set',
            args: font
          };
        }

        dropdown.remove = {
         title: this.lang.get('remove-font-weight'),
         api: 'plugin.lineheight.remove'
       };

       var $button = this.toolbar.addButton('lineheight', { title: this.lang.get('lineheight') });
       $button.setIcon('<i class="re-icon-fontsize"></i>');
       $button.setDropdown(dropdown);
     },
     set: function(value)
     {
      var args = {
       tag: 'span',
       style: { 'line-height': value },
       type: 'toggle'
     };

     this.inline.format(args);
   },
   remove: function()
   {
     this.inline.remove({ style: 'line-height' });
   }
 });
})(Redactor);