# Fluence Inference for Hermes Agent

Adds [Fluence Inference](https://inference.fluence.cloud) to Hermes Agent as a model provider (provider id `fluence`). Fluence Inference is an OpenAI-compatible router. Maintained by Daniel, who works at Fluence.

## Install

1. Create an API key at [inference.fluence.cloud/app/keys](https://inference.fluence.cloud/app/keys).
2. Install the plugin:

   ```sh
   hermes plugins install danielsdlv/hermes-provider-fluence --enable
   ```

3. Run `hermes model`, choose **Fluence Inference**, enter the key when prompted for `FLUENCE_API_KEY`, and pick a model.

The model picker shows the models that Fluence marks as supporting tool calling on Chat Completions.

## What leaves your machine

- Chat requests go to `https://api.fluence.cloud/v1`: conversation content, tool definitions and results, and your API key. Fluence routes each request to an upstream model provider.
- The model list comes from `https://api.fluence.cloud/v1/models`. The plugin's request for the picker carries no key. Hermes itself also reads this address with your key.
- Setting `FLUENCE_BASE_URL` sends both to the address you give instead.
- Some models carry a `route_disclosure` field in the model list (for example `custom_system_prompt`). Check it before you choose a model.

The plugin reads no local files, stores no credentials and sends no telemetry.

## Links

- [API docs](https://inference.fluence.cloud/docs)
