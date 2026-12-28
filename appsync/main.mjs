import { Amplify } from 'aws-amplify';
import { generateClient } from 'aws-amplify/data';
import config from './aws-exports.js';
import * as queries from './src/graphql/queries.js';

Amplify.configure(config);

const client = generateClient();

const LIST_MY_APPSYNCS = /* GraphQL */ `
  query ListMyAppsyncs {
    listMyAppsyncs {
      items {
        pk
        fruit
        level
      }
    }
  }
`;

async function fetchMyAppsyncs(query) {
  const { data, errors } = await client.graphql({
    query: query,
  });
  if (errors) console.error(errors);
  console.log(data.listMyAppsyncs.items);
  return data.listMyAppsyncs.items;
}

fetchMyAppsyncs(LIST_MY_APPSYNCS);
fetchMyAppsyncs(queries.listMyAppsyncs);