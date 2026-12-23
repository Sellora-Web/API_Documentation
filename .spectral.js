// Validate the assembled API so the schema check sees each external Path Item.
const { oas } = require('@stoplight/spectral-rulesets');

module.exports = {
  extends: [oas],
  rules: {
    'oas3-schema': { ...oas.rules['oas3-schema'], resolved: true },
  },
};
