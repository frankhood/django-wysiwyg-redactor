(function($R)
{
  $R.add('plugin', 'fontweight', {
    translations: {
      en: {
        "weight": "Peso",
        "fontweight": "Font Weight",
        "remove-font-weight":  "Remove Font Weight"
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
            this.fontweights = (this.opts.fontweights) ? this.opts.fontweights : ['100', '200', '300', '400', '500', '600', '700', '800', '900'];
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
            api: 'plugin.fontweight.set',
            args: font
          };
        }

        dropdown.remove = {
         title: this.lang.get('remove-font-weight'),
         api: 'plugin.fontweight.remove'
       };

       var $button = this.toolbar.addButton('fontweight', { title: this.lang.get('fontweight') });
       $button.setIcon('<i class="re-icon-fontweight">'+this.lang.get('weight')+'</i>');
       $button.setDropdown(dropdown);
     },
     set: function(value)
     {
      var args = {
       tag: 'span',
       style: { 'font-weight': value },
       type: 'toggle'
     };

     this.inline.format(args);
   },
   remove: function()
   {
     this.inline.remove({ style: 'font-weight' });
   }
 });
})(Redactor);