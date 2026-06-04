(function($R){
  $R.add('plugin', 'fontfamily', {
    translations: {
      en: {
        "weight": "Font",
        "fontfamily": "Font Family",
        "remove-fontfamily":  "Remove Font Family"
      }
    },
    init: function(app){
      this.app = app;
      this.opts = app.opts;
      this.lang = app.lang;
      this.inline = app.inline;
      this.toolbar = app.toolbar;
      this.fontfamilies = (this.opts.fontfamilies) ? this.opts.fontfamilies : ['Default', 'Grotesk Display', 'Grotesk Text', 'Caslon'];
    },
    // public
    start: function(){
      var dropdown = {};
      for (var i = 0; i < this.fontfamilies.length; i++){
        var font = this.fontfamilies[i];
        dropdown[i] = {
          title: font.replace(/'/g, ''),
          api: 'plugin.fontfamily.set',
          args: font
        };
      }

      dropdown.remove = {
        title: this.lang.get('remove-fontfamily'),
        api: 'plugin.fontfamily.remove'
      };

      var $button = this.toolbar.addButton('fontfamily', { title: this.lang.get('fontfamily') });
      $button.setIcon('<i class="re-icon-fontfamily"></i>');
      $button.setDropdown(dropdown);
    },
    set: function(value){

      /*
        .NHGD(){
          font-family: neue-haas-grotesk-display, sans-serif;
        }
        .NHGT(){
          font-family: neue-haas-grotesk-text,sans-serif;
        }
        .ACP(){
          font-family: adobe-caslon-pro,serif;
        }
      */
      var familyname;
      switch(value) {
        case 'Grotesk Display':
          familyname = 'neue-haas-grotesk-display, sans-serif'
          break;
        case 'Grotesk Text':
          familyname = 'neue-haas-grotesk-text,sans-serif'
          break;
        case 'Caslon':
          familyname = 'adobe-caslon-pro,serif'
          break;
        default:
          familyname = 'inherit'
      }
      var args = {
        tag: 'span',
        style: { 'font-family': familyname },
        type: 'toggle'
      };

      this.inline.format(args);
    },
    remove: function(){
      this.inline.remove({ style: 'font-family' });
    }
  });
})(Redactor);