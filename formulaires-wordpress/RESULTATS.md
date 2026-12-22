# Résultats : extensions de formulaires WordPress

Produit par `synthese.py` depuis `brut/`. Octets transférés (gzip d'Apache), médiane de trois passages. Ko = 1 000 octets.

## Poids des pages

Thème seul, sans extension : 1 feuille (4,7 Ko), 1 script (1,8 Ko).

| Extension | Page avec formulaire : feuilles | scripts | jQuery | HTML (Ko) | Page sans formulaire : feuilles | scripts | jQuery | Tiers | Cookies au premier GET |
|---|---|---|---|---|---|---|---|---|---|
| contact-form-7 6.2.6 | 2 (5,7 Ko) | 5 (14,7 Ko) | non | 11,1 | 2 (5,7 Ko) | 5 (14,7 Ko) | non | aucun | aucun |
| wpforms-lite 2.0.6 | 2 (21,3 Ko) | 12 (79,9 Ko) | oui | 13,5 | 1 (4,7 Ko) | 1 (1,8 Ko) | non | aucun | aucun |
| fluentform 7.0.1 | 3 (13,5 Ko) | 4 (60,1 Ko) | oui | 12,9 | 1 (4,7 Ko) | 1 (1,8 Ko) | non | aucun | aucun |
| ninja-forms 3.16.4 | 2 (8,7 Ko) | 7 (109,3 Ko) | oui | 15,8 | 1 (4,7 Ko) | 1 (1,8 Ko) | non | aucun | aucun |
| formidable 7.3 | 2 (12,6 Ko) | 4 (54,6 Ko) | oui | 11,8 | 2 (12,6 Ko) | 1 (1,8 Ko) | non | aucun | aucun |
| forminator 1.59.0 | 7 (19,0 Ko) | 8 (133,5 Ko) | oui | 13,6 | 1 (4,7 Ko) | 1 (1,8 Ko) | non | aucun | aucun |
| sureforms 2.14.7 | 6 (22,1 Ko) | 6 (28,0 Ko) | non | 13,4 | 1 (4,7 Ko) | 1 (1,8 Ko) | non | aucun | aucun |

### Ajout par rapport à une page sans aucune extension

| Extension | Page avec formulaire : fichiers | Ko | Page sans formulaire : fichiers | Ko |
|---|---|---|---|---|
| contact-form-7 6.2.6 | 5 | 13,9 | 5 | 13,9 |
| wpforms-lite 2.0.6 | 12 | 94,7 | 0 | 0,0 |
| fluentform 7.0.1 | 5 | 67,1 | 0 | 0,0 |
| ninja-forms 3.16.4 | 7 | 111,5 | 0 | 0,0 |
| formidable 7.3 | 4 | 60,7 | 1 | 7,9 |
| forminator 1.59.0 | 13 | 146,0 | 0 | 0,0 |
| sureforms 2.14.7 | 10 | 43,6 | 0 | 0,0 |

## Envois

Un passage par cas. « Entrées » et « courriels » : lignes ajoutées en base et appels à `wp_mail()` pendant l'envoi.

### contact-form-7 6.2.6

| Cas | Requête d'envoi (code) | Entrées | Courriels | Écouteur du wiki | Texte affiché |
|---|---|---|---|---|---|
| normal | `/wp-json/contact-form-7/v1/contact-forms/6/feedback` (200) | 0 | 1 | 1 | Contact Thank you for your message. It has been sent. Your name Your email Subject Your message (optional) Thank you for your message. It has been sent. |
| jeton-perime | `/wp-json/contact-form-7/v1/contact-forms/6/feedback` (200) | 0 | 1 | 1 | Contact Thank you for your message. It has been sent. Your name Your email Subject Your message (optional) Thank you for your message. It has been sent. |
| courriel-refuse | `/wp-json/contact-form-7/v1/contact-forms/6/feedback` (200) | 0 | 1 | 0 | Contact There was an error trying to send your message. Please try again later. Your name Your email Subject Your message (optional) There was an error trying to send you |
| rest-bloque | `/wp-json/contact-form-7/v1/contact-forms/6/feedback` (403) | 0 | 0 | 0 | Contact Your name Your email Subject Your message (optional)  |
| ajax-bloque | `/wp-json/contact-form-7/v1/contact-forms/6/feedback` (200) | 0 | 1 | 1 | Contact Thank you for your message. It has been sent. Your name Your email Subject Your message (optional) Thank you for your message. It has been sent. |
| sans-js | `/contact/` (200) | 0 | 1 | sans objet | Contact Thank you for your message. It has been sent. Your name Your email Subject Your message (optional) Thank you for your message. It has been sent. |

Événements de l'envoi normal, dans l'ordre : `wpcf7statuschanged` (DOM), `wpcf7beforesubmit` (DOM), `wpcf7mailsent` (DOM), `wpcf7submit` (DOM), `wpcf7reset` (DOM)

### wpforms-lite 2.0.6

| Cas | Requête d'envoi (code) | Entrées | Courriels | Écouteur du wiki | Texte affiché |
|---|---|---|---|---|---|
| normal | `/wp-admin/admin-ajax.php` (200) | 0 | 1 | 1 | Contact Thanks for contacting us! We will be in touch with you shortly. |
| jeton-perime | `/wp-admin/admin-ajax.php` (200) | 0 | 1 | 1 | Contact Thanks for contacting us! We will be in touch with you shortly. |
| courriel-refuse | `/wp-admin/admin-ajax.php` (200) | 0 | 1 | 1 | Contact Thanks for contacting us! We will be in touch with you shortly. |
| rest-bloque | `/wp-admin/admin-ajax.php` (200) | 0 | 1 | 1 | Contact Thanks for contacting us! We will be in touch with you shortly. |
| ajax-bloque | `/wp-admin/admin-ajax.php` (403) | 0 | 0 | 0 | Contact Name * First Last Email Message Name Email * Comment or Message Submit |
| sans-js | `/contact/` (200) | 0 | 0 | sans objet | Contact Please enable JavaScript in your browser to complete this form. Attempt to submit corrupted post data. Name * First Last Email Name or Email * Comment or Message  |

Événements de l'envoi normal, dans l'ordre : `wpformsFormSubmitButtonDisable` (jQuery), `wpformsBeforeFormSubmit` (jQuery), `wpformsAjaxBeforeSubmit` (jQuery), `wpformsAjaxSubmitSuccess` (jQuery), `wpformsAjaxSubmitSuccessConfirmation` (jQuery), `wpformsFormSubmitButtonRestore` (jQuery), `wpformsAjaxSubmitCompleted` (jQuery)

### fluentform 7.0.1

| Cas | Requête d'envoi (code) | Entrées | Courriels | Écouteur du wiki | Texte affiché |
|---|---|---|---|---|---|
| normal | `/wp-admin/admin-ajax.php?…` (200) | 1 | 0 | 1 | Contact Thank you for your message. We will get in touch with you shortly |
| jeton-perime | `/wp-admin/admin-ajax.php?…` (200) | 1 | 0 | 1 | Contact Thank you for your message. We will get in touch with you shortly |
| courriel-refuse | `/wp-admin/admin-ajax.php?…` (200) | 1 | 0 | 1 | Contact Thank you for your message. We will get in touch with you shortly |
| rest-bloque | `/wp-admin/admin-ajax.php?…` (200) | 1 | 0 | 1 | Contact Thank you for your message. We will get in touch with you shortly |
| ajax-bloque | `/wp-admin/admin-ajax.php?…` (403) | 0 | 0 | 0 | Contact Contact Form Demo First Name Last Name Email Subject Your Message Submit Form bloque× |
| sans-js | `/contact/` (200) | 0 | 0 | sans objet | Contact Contact Form Demo First Name Last Name Email Subject Your Message Submit Form |

Événements de l'envoi normal, dans l'ordre : `fluentform_form_submitted` (DOM), `fluentform_submission_success` (jQuery), `fluentform_submission_success` (DOM)

### ninja-forms 3.16.4

| Cas | Requête d'envoi (code) | Entrées | Courriels | Écouteur du wiki | Texte affiché |
|---|---|---|---|---|---|
| normal | `/wp-admin/admin-ajax.php` (200) | 1 | 2 | 1 | Contact Form submitted successfully. A confirmation email was sent to essai@example.com. |
| jeton-perime | `/wp-admin/admin-ajax.php` (200), `/wp-admin/admin-ajax.php` (200) | 1 | 2 | 1 | Contact Form submitted successfully. A confirmation email was sent to essai@example.com. |
| courriel-refuse | `/wp-admin/admin-ajax.php` (200) | 1 | 2 | 1 | Contact Form submitted successfully. A confirmation email was sent to essai@example.com. |
| rest-bloque | `/wp-admin/admin-ajax.php` (200) | 1 | 2 | 1 | Contact Form submitted successfully. A confirmation email was sent to essai@example.com. |
| ajax-bloque | `/wp-admin/admin-ajax.php` (403) | 0 | 0 | 0 | Contact Contact Me Fields marked with an * are required Name * Email * Message * Something went wrong and your form wasn't sent. Please check your connection and try agai |
| sans-js | formulaire absent | | | | |

Événements de l'envoi normal, dans l'ordre : `nfFormSubmitResponse` (jQuery)

### formidable 7.3

| Cas | Requête d'envoi (code) | Entrées | Courriels | Écouteur du wiki | Texte affiché |
|---|---|---|---|---|---|
| normal | `/contact/` (200) | 1 | 1 | 0 | Contact Your responses were successfully submitted. Thank you! |
| jeton-perime | `/contact/` (200) | 1 | 1 | 0 | Contact Your responses were successfully submitted. Thank you! |
| courriel-refuse | `/contact/` (200) | 1 | 1 | 0 | Contact Your responses were successfully submitted. Thank you! |
| rest-bloque | `/contact/` (200) | 1 | 1 | 0 | Contact Your responses were successfully submitted. Thank you! |
| ajax-bloque | `/contact/` (200) | 1 | 1 | 0 | Contact Your responses were successfully submitted. Thank you! |
| sans-js | `/contact/` (200) | 1 | 1 | sans objet | Contact Your responses were successfully submitted. Thank you! |
| normal-ajax | `/wp-admin/admin-ajax.php` (200) | 1 | 1 | 1 | Contact Your responses were successfully submitted. Thank you! |

Événements de l'envoi normal, dans l'ordre : 

### forminator 1.59.0

| Cas | Requête d'envoi (code) | Entrées | Courriels | Écouteur du wiki | Texte affiché |
|---|---|---|---|---|---|
| normal | `/wp-admin/admin-ajax.php` (200), `/wp-admin/admin-ajax.php` (200) | 1 | 1 | 1 | Contact Thanks for contacting us! We’ll be in touch shortly. First Name * Email Address * Phone Number Message 36 / 180 Submit |
| jeton-perime | `/wp-admin/admin-ajax.php` (200), `/wp-admin/admin-ajax.php` (200) | 0 | 0 | 0 | Contact An error occurred while processing the form. Please try again (Invalid nonce. Please refresh your browser.) First Name * Email Address * Phone Number Message 42 / |
| courriel-refuse | `/wp-admin/admin-ajax.php` (200), `/wp-admin/admin-ajax.php` (200) | 1 | 1 | 1 | Contact Thanks for contacting us! We’ll be in touch shortly. First Name * Email Address * Phone Number Message 45 / 180 Submit |
| rest-bloque | `/wp-admin/admin-ajax.php` (200), `/wp-admin/admin-ajax.php` (200) | 1 | 1 | 1 | Contact Thanks for contacting us! We’ll be in touch shortly. First Name * Email Address * Phone Number Message 41 / 180 Submit |
| ajax-bloque | `/wp-admin/admin-ajax.php` (403), `/wp-admin/admin-ajax.php` (403) | 0 | 0 | 0 | Contact An error occurred while processing the form. Please try again First Name * Email Address * Phone Number Message 41 / 180 Submit |
| sans-js | bouton d'envoi absent | | | | Contact  |

Événements de l'envoi normal, dans l'ordre : `validation:showError` (jQuery), `validation:focusout` (jQuery), `before:forminator:form:submit` (jQuery), `forminator:field:condition:toggled` (jQuery), `forminator.front.condition.restart` (jQuery), `forminator:form:submit:success` (jQuery), `after:forminator:form:submit` (jQuery), `forminator:form:submit:complete` (jQuery), `validation:unhighlight` (jQuery)

### sureforms 2.14.7

| Cas | Requête d'envoi (code) | Entrées | Courriels | Écouteur du wiki | Texte affiché |
|---|---|---|---|---|---|
| normal | `/wp-json/sureforms/v1/submit-form` (200) | 1 | 1 | 1 | Contact Thank you Your form has been submitted successfully. We'll review your details and get back to you soon. |
| jeton-perime | `/wp-json/sureforms/v1/submit-form` (200) | 1 | 1 | 1 | Contact Thank you Your form has been submitted successfully. We'll review your details and get back to you soon. |
| courriel-refuse | `/wp-json/sureforms/v1/submit-form` (200) | 1 | 1 | 1 | Contact Thank you Your form has been submitted successfully. We'll review your details and get back to you soon. |
| rest-bloque | `/wp-json/sureforms/v1/submit-form` (403), `/wp-json/sureforms/v1/log-client-error` (403) | 0 | 0 | 0 | Contact Nom * Adresse * Message * Submit An error occurred while submitting your form. Please try again. |
| ajax-bloque | `/wp-json/sureforms/v1/submit-form` (200) | 1 | 1 | 1 | Contact Thank you Your form has been submitted successfully. We'll review your details and get back to you soon. |
| sans-js | `/contact/` (200) | 0 | 0 | sans objet | Contact Nom * Adresse * Message * Submit |

Événements de l'envoi normal, dans l'ordre : `srfm_form_submission_start` (DOM), `srfm_on_trigger_form_submission` (DOM), `srfm_form_submission_success` (DOM), `srfm_on_show_success_message` (DOM), `srfm_form_submission_stop` (DOM)

## Chargement conditionnel de Contact Form 7 (`conditionnel/`)

```text
sans mu-plugin, reCAPTCHA /contact/ :  1 contact-form-7/includes/css/styles.css 1 contact-form-7/includes/js/index.js 1 contact-form-7/includes/swv/js/index.js 1 recaptcha/api.js 1 recaptcha/index.js 
sans mu-plugin, reCAPTCHA /temoin/ :  1 contact-form-7/includes/css/styles.css 1 contact-form-7/includes/js/index.js 1 contact-form-7/includes/swv/js/index.js 1 recaptcha/api.js 1 recaptcha/index.js 
avec mu-plugin, code court /contact/ :  1 contact-form-7/includes/css/styles.css 1 contact-form-7/includes/js/index.js 1 contact-form-7/includes/swv/js/index.js 1 recaptcha/api.js 1 recaptcha/index.js 
avec mu-plugin, code court /temoin/ : 
avec mu-plugin, bloc /contact/ :  1 contact-form-7/includes/css/styles.css 1 contact-form-7/includes/js/index.js 1 contact-form-7/includes/swv/js/index.js 1 recaptcha/api.js 1 recaptcha/index.js 
avec mu-plugin, bloc /temoin/ : 
avec mu-plugin, Turnstile /contact/ :  1 contact-form-7/includes/css/styles.css 1 contact-form-7/includes/js/index.js 1 contact-form-7/includes/swv/js/index.js 1 turnstile/v0/api.js 
avec mu-plugin, Turnstile /temoin/ : 
sans mu-plugin, Turnstile /contact/ :  1 contact-form-7/includes/css/styles.css 1 contact-form-7/includes/js/index.js 1 contact-form-7/includes/swv/js/index.js 1 turnstile/v0/api.js 
sans mu-plugin, Turnstile /temoin/ :  1 contact-form-7/includes/css/styles.css 1 contact-form-7/includes/js/index.js 1 contact-form-7/includes/swv/js/index.js 1 turnstile/v0/api.js 
racine REST de l'extension, visiteur : 200
```
