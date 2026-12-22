// Écouteurs publiés dans le wiki : un push par envoi accepté, quelle que soit l'extension
(function () {
  function pousser(source, id) { window.dataLayer = window.dataLayer || []; window.dataLayer.push({ event: 'form_submit_success', source: source, form_id: String(id) }); }
  document.addEventListener('wpcf7mailsent', function (e) { pousser('contact-form-7', e.detail.contactFormId); });
  document.addEventListener('fluentform_submission_success', function (e) { pousser('fluentform', e.detail.config && e.detail.config.id); });
  document.addEventListener('srfm_form_submission_success', function (e) { pousser('sureforms', e.detail.formId); });
  if (!window.jQuery) return;
  jQuery(document).on('wpformsAjaxSubmitSuccess', function (e) { pousser('wpforms', jQuery(e.target).data('formid')); });
  jQuery(document).on('frmFormComplete', function (e, form) { pousser('formidable', jQuery(form).find('input[name="form_id"]').val()); });
  jQuery(document).on('forminator:form:submit:success', function (e) { pousser('forminator', jQuery(e.target).data('form-id')); });
  jQuery(document).on('nfFormSubmitResponse', function (e, data) {
    var err = data && data.response && data.response.errors;
    if (err && Object.keys(err).length) return;
    pousser('ninja-forms', data.id);
  });
})();
