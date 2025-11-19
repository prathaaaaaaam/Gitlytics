FROM node:20-slim

WORKDIR /app

COPY package.json ./
COPY webpack.config.js ./
COPY .babelrc ./
RUN npm install

COPY public ./public
COPY src ./src

EXPOSE 3000

CMD ["npm", "start"]
