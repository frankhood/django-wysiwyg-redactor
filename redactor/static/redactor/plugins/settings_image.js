(function($R)
{
    $R.add('plugin', 'settings_image', {
    	init: function(app)
        {
            /*
             * Here you can override redactor options.
             * @imageUpload is overwritten if it is defined in redactor_settings.py
             */
            if (app.opts.redactorOptions.image_upload_endpoint){
                app.opts.imageUpload = app.opts.redactorOptions.image_upload_endpoint;
            }
        }
    });
})(Redactor);