# Text, Data, APIs, and Security

Working with text and common data formats, calling web APIs, and basic cryptography.

## Setup

Install only what the example you run imports. The whole folder uses:

```sh
python -m pip install requests beautifulsoup4 pandas openpyxl matplotlib reportlab fpdf pypdf pdfminer.six cryptography
```

## Before you run anything

Several examples read sample files such as `example.pdf` that are not included; create your own first. The API examples call `api.example.com`, which is a placeholder.

## Try it

From this folder:

```sh
python 001_regex_extract_key_value_pairs.py
```

## Examples

### Regular expressions

From simple searches to validating emails, phone numbers and passwords.

- [001_regex_extract_key_value_pairs.py](001_regex_extract_key_value_pairs.py)
- [002_search_pattern_in_string.py](002_search_pattern_in_string.py)
- [003_match_pattern_at_start.py](003_match_pattern_at_start.py)
- [004_find_all_matches_pattern.py](004_find_all_matches_pattern.py)
- [005_replace_pattern_in_string.py](005_replace_pattern_in_string.py)
- [006_compile_pattern_and_match.py](006_compile_pattern_and_match.py)
- [007_split_string_by_comma.py](007_split_string_by_comma.py)
- [008_search_and_group_pattern.py](008_search_and_group_pattern.py)
- [009_greedy_vs_non_greedy_match.py](009_greedy_vs_non_greedy_match.py)
- [010_find_non_vowel_characters.py](010_find_non_vowel_characters.py)
- [011_find_fruit_names.py](011_find_fruit_names.py)
- [012_nested_groups_match.py](012_nested_groups_match.py)
- [013_validate_email_format.py](013_validate_email_format.py)
- [014_find_dates_in_text.py](014_find_dates_in_text.py)
- [015_validate_phone_number.py](015_validate_phone_number.py)
- [016_extract_hashtags.py](016_extract_hashtags.py)
- [017_extract_domain_from_url.py](017_extract_domain_from_url.py)
- [018_remove_html_tags.py](018_remove_html_tags.py)
- [019_validate_password.py](019_validate_password.py)
- [020_split_text_by_multiple_delimiters.py](020_split_text_by_multiple_delimiters.py)
- [021_extract_ip_addresses.py](021_extract_ip_addresses.py)
- [022_find_capitalized_words.py](022_find_capitalized_words.py)

### Cleaning data

Missing values, scaling and encoding categories.

- [023_replace_none_with_mean.py](023_replace_none_with_mean.py)
- [024_normalize_data.py](024_normalize_data.py)
- [025_encode_categories.py](025_encode_categories.py)

### Text, dates and web pages

- [026_process_text.py](026_process_text.py)
- [027_parse_date.py](027_parse_date.py)
- [028_scrape_website.py](028_scrape_website.py)

### JSON and XML

- [029_read_json_file.py](029_read_json_file.py)
- [030_parse_json_string.py](030_parse_json_string.py)
- [031_write_json_to_file.py](031_write_json_to_file.py)
- [032_convert_dict_to_json_string.py](032_convert_dict_to_json_string.py)
- [033_parse_xml.py](033_parse_xml.py)
- [034_parse_xml_from_string.py](034_parse_xml_from_string.py)
- [035_create_and_write_xml.py](035_create_and_write_xml.py)

### CSV and Excel

- [036_read_csv_file.py](036_read_csv_file.py)
- [037_read_csv_as_dict.py](037_read_csv_as_dict.py)
- [038_write_csv_file.py](038_write_csv_file.py)
- [039_write_csv_with_dict.py](039_write_csv_with_dict.py)
- [040_create_and_save_excel.py](040_create_and_save_excel.py)
- [041_read_excel_file.py](041_read_excel_file.py)
- [042_apply_styles_and_formulas.py](042_apply_styles_and_formulas.py)
- [043_sales_analysis.py](043_sales_analysis.py)

### Logging

- [044_logging_example.py](044_logging_example.py)

### PDF files

Creating PDFs and extracting pages or text.

- [045_generate_pdf.py](045_generate_pdf.py)
- [046_extract_first_page_from_pdf.py](046_extract_first_page_from_pdf.py)
- [047_extract_text_from_pdf.py](047_extract_text_from_pdf.py)
- [048_create_pdf_with_fpdf.py](048_create_pdf_with_fpdf.py)

### Web APIs

Query parameters, POST, PUT, DELETE and checking responses.

- [049_api_request_with_params.py](049_api_request_with_params.py)
- [050_send_post_request.py](050_send_post_request.py)
- [051_update_and_delete_user.py](051_update_and_delete_user.py)
- [052_handle_api_response.py](052_handle_api_response.py)

### Encryption and hashing

Symmetric and asymmetric encryption, and salted password hashes.

- [053_encrypt_decrypt_data.py](053_encrypt_decrypt_data.py)
- [054_asymmetric_encryption_decryption.py](054_asymmetric_encryption_decryption.py)
- [055_hash_password_with_salt.py](055_hash_password_with_salt.py)

---

[Back to all topics](../README.md)
